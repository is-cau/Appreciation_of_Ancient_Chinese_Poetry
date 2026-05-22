import 'dart:math' as math;
import 'package:flutter/material.dart';
import '../../shared/models/models.dart';
import 'theme.dart';

/// 宣纸背景：纹理+轻微噪点，由Painter实时生成，无需图片资源。
class PaperBackground extends StatelessWidget {
  final Widget child;
  final bool darkMode;
  const PaperBackground({super.key, required this.child, this.darkMode = false});

  @override
  Widget build(BuildContext context) {
    final isDark = Theme.of(context).brightness == Brightness.dark;
    return Container(
      decoration: BoxDecoration(
        gradient: RadialGradient(
          center: const Alignment(0, -0.3),
          radius: 1.4,
          colors: isDark
              ? [GuFengColors.paperNightLight, GuFengColors.paperNight]
              : [GuFengColors.paper, GuFengColors.paperDark],
        ),
      ),
      child: CustomPaint(
        painter: _PaperTexturePainter(isDark: isDark),
        child: child,
      ),
    );
  }
}

class _PaperTexturePainter extends CustomPainter {
  final bool isDark;
  _PaperTexturePainter({required this.isDark});

  @override
  void paint(Canvas canvas, Size size) {
    final rng = math.Random(42);
    final paint = Paint()
      ..color = (isDark ? Colors.white : Colors.black).withValues(alpha: 0.012);

    // 纤维状斑点 - 大幅减少
    for (int i = 0; i < 120; i++) {
      final x = rng.nextDouble() * size.width;
      final y = rng.nextDouble() * size.height;
      final r = rng.nextDouble() * 1.2 + 0.2;
      canvas.drawCircle(Offset(x, y), r, paint);
    }

    // 横向轻纹 - 几乎不可见，仅作肌理
    final linePaint = Paint()
      ..color = (isDark ? Colors.white : Colors.black).withValues(alpha: 0.006)
      ..strokeWidth = 0.4;
    for (int i = 0; i < 18; i++) {
      final y = rng.nextDouble() * size.height;
      canvas.drawLine(Offset(0, y), Offset(size.width, y), linePaint);
    }
  }

  @override
  bool shouldRepaint(covariant _PaperTexturePainter old) => old.isDark != isDark;
}

/// 朱砂印章 - 圆润柔和
class SealStamp extends StatelessWidget {
  final String text;
  final double size;
  final bool active;
  const SealStamp({
    super.key,
    required this.text,
    this.size = 48,
    this.active = true,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      width: size,
      height: size,
      decoration: BoxDecoration(
        color: active ? GuFengColors.cinnabar.withValues(alpha: 0.85) : Colors.transparent,
        border: Border.all(
          color: GuFengColors.cinnabar.withValues(alpha: 0.85),
          width: active ? 0 : 1.2,
        ),
        borderRadius: BorderRadius.circular(8),
      ),
      alignment: Alignment.center,
      child: Text(
        text,
        style: TextStyle(
          color: active ? GuFengColors.paper : GuFengColors.cinnabar,
          fontSize: size * 0.36,
          fontWeight: FontWeight.w500,
          letterSpacing: 1,
          fontFamily: 'serif',
        ),
      ),
    );
  }
}

/// 古风装饰边框 - 四角云纹
class CornerBorder extends StatelessWidget {
  final Widget child;
  final EdgeInsetsGeometry padding;
  final Color? color;
  const CornerBorder({
    super.key,
    required this.child,
    this.padding = const EdgeInsets.all(24),
    this.color,
  });
  @override
  Widget build(BuildContext context) {
    final c = color ?? Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.28);
    return CustomPaint(
      painter: _CornerPainter(color: c),
      child: Padding(padding: padding, child: child),
    );
  }
}

class _CornerPainter extends CustomPainter {
  final Color color;
  _CornerPainter({required this.color});

  @override
  void paint(Canvas canvas, Size size) {
    final paint = Paint()
      ..color = color
      ..strokeWidth = 0.8
      ..style = PaintingStyle.stroke
      ..strokeCap = StrokeCap.round;
    const len = 14.0;
    const inset = 10.0;

    void corner(Offset o, bool right, bool bottom) {
      final dx = right ? -1.0 : 1.0;
      final dy = bottom ? -1.0 : 1.0;
      final path = Path()
        ..moveTo(o.dx + dx * len, o.dy)
        ..lineTo(o.dx, o.dy)
        ..lineTo(o.dx, o.dy + dy * len);
      canvas.drawPath(path, paint);
    }

    corner(const Offset(inset, inset), false, false);
    corner(Offset(size.width - inset, inset), true, false);
    corner(Offset(inset, size.height - inset), false, true);
    corner(Offset(size.width - inset, size.height - inset), true, true);
  }

  @override
  bool shouldRepaint(covariant _CornerPainter old) => old.color != color;
}

/// 竖向分隔线 - 类似书页装饰
class VerticalDivider extends StatelessWidget {
  final double height;
  const VerticalDivider({super.key, this.height = 80});

  @override
  Widget build(BuildContext context) {
    final c = Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.3);
    return Container(width: 1, height: height, color: c);
  }
}

/// 完整的字词注解区块（含释义）— 列表形式，每行一个词
class WordNoteSection extends StatelessWidget {
  final List<WordNote> notes;
  const WordNoteSection({super.key, required this.notes});

  @override
  Widget build(BuildContext context) {
    if (notes.isEmpty) return const SizedBox.shrink();

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        for (final note in notes)
          Padding(
            padding: const EdgeInsets.only(bottom: 12),
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Container(
                  padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                  decoration: BoxDecoration(
                    color: GuFengColors.cinnabar.withValues(alpha: 0.08),
                    borderRadius: BorderRadius.circular(6),
                    border: Border.all(
                      color: GuFengColors.cinnabar.withValues(alpha: 0.2),
                      width: 0.8,
                    ),
                  ),
                  child: RichText(
                    text: TextSpan(
                      style: const TextStyle(fontFamily: 'serif', fontSize: 14),
                      children: [
                        TextSpan(
                          text: note.word,
                          style: const TextStyle(
                            color: GuFengColors.cinnabar,
                            fontWeight: FontWeight.w500,
                          ),
                        ),
                        if (note.pinyin.isNotEmpty)
                          TextSpan(
                            text: '  ${note.pinyin}',
                            style: TextStyle(
                              color: GuFengColors.cinnabar.withValues(alpha: 0.7),
                              fontSize: 12,
                              fontStyle: FontStyle.italic,
                            ),
                          ),
                      ],
                    ),
                  ),
                ),
                if (note.meaning.isNotEmpty) ...[
                  const SizedBox(width: 12),
                  Expanded(
                    child: Padding(
                      padding: const EdgeInsets.only(top: 4),
                      child: Text(
                        note.meaning,
                        style: Theme.of(context).textTheme.bodySmall?.copyWith(
                              height: 1.7,
                              color: Theme.of(context)
                                  .colorScheme
                                  .onSurface
                                  .withValues(alpha: 0.72),
                            ),
                      ),
                    ),
                  ),
                ],
              ],
            ),
          ),
      ],
    );
  }
}

/// 古风按钮 - 极简墨色描边
class InkButton extends StatelessWidget {
  final String label;
  final VoidCallback? onTap;
  final IconData? icon;
  final bool filled;

  const InkButton({
    super.key,
    required this.label,
    this.onTap,
    this.icon,
    this.filled = false,
  });

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final fg = filled ? scheme.onPrimary : scheme.onSurface;
    final bg = filled ? scheme.primary : Colors.transparent;
    final border = filled ? Colors.transparent : scheme.onSurface.withValues(alpha: 0.5);

    return Material(
      color: bg,
      shape: RoundedRectangleBorder(
        side: BorderSide(color: border, width: 0.8),
        borderRadius: BorderRadius.circular(24),
      ),
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(24),
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 28, vertical: 13),
          child: Row(
            mainAxisSize: MainAxisSize.min,
            children: [
              if (icon != null) ...[
                Icon(icon, size: 15, color: fg),
                const SizedBox(width: 8),
              ],
              Text(
                label,
                style: TextStyle(
                  color: fg,
                  fontSize: 14,
                  letterSpacing: 3,
                  fontFamily: 'serif',
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
