import 'dart:math';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../shared/models/models.dart';
import '../../shared/providers/repositories.dart';
import '../../core/theme/theme.dart';
import '../../core/theme/decorations.dart';
import '../detail/detail_page.dart';

class DrawPage extends ConsumerStatefulWidget {
  const DrawPage({super.key});

  @override
  ConsumerState<DrawPage> createState() => _DrawPageState();
}

class _DrawPageState extends ConsumerState<DrawPage>
    with TickerProviderStateMixin {
  FamousLine? _currentLine;
  Poem? _currentPoem;
  bool _isDrawing = false;
  bool _showResult = false;
  List<int> _drawnIds = [];

  late final AnimationController _tubeShake;
  late final AnimationController _signFly;
  late final AnimationController _signReveal;

  @override
  void initState() {
    super.initState();
    _tubeShake = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 1400),
    );
    _signFly = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 700),
    );
    _signReveal = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 600),
    );

    _signFly.addStatusListener((status) {
      if (status == AnimationStatus.completed) {
        _signReveal.forward();
      }
    });
    _signReveal.addStatusListener((status) {
      if (status == AnimationStatus.completed) {
        setState(() => _showResult = true);
      }
    });
  }

  @override
  void dispose() {
    _tubeShake.dispose();
    _signFly.dispose();
    _signReveal.dispose();
    super.dispose();
  }

  void _draw() async {
    if (_isDrawing) return;

    final repo = ref.read(poemRepositoryProvider).valueOrNull;
    if (repo == null) return;

    setState(() {
      _isDrawing = true;
      _showResult = false;
      _currentLine = null;
      _currentPoem = null;
    });

    HapticFeedback.mediumImpact();

    // 优先抽未抽过的
    final remaining = repo.lines
        .where((l) => !_drawnIds.contains(l.id))
        .toList();
    final pool = remaining.isNotEmpty ? remaining : repo.lines;
    if (remaining.isEmpty) _drawnIds = [];

    final chosen = pool[Random().nextInt(pool.length)];
    _drawnIds.add(chosen.id);

    final poem = repo.poemById(chosen.poemId);

    setState(() {
      _currentLine = chosen;
      _currentPoem = poem;
    });

    await _tubeShake.forward(from: 0);
    await Future.delayed(const Duration(milliseconds: 200));
    _signFly.forward(from: 0);
  }

  void _reset() {
    setState(() {
      _showResult = false;
      _currentLine = null;
      _currentPoem = null;
      _isDrawing = false;
    });
    _signReveal.reverse(from: 1);
    _signFly.reverse(from: 1);
  }

  @override
  Widget build(BuildContext context) {
    final repoAsync = ref.watch(poemRepositoryProvider);

    return Scaffold(
      body: PaperBackground(
        child: SafeArea(
          child: repoAsync.when(
            loading: () => const Center(child: _LoadingIndicator()),
            error: (e, _) => Center(child: Text('加载失败: $e')),
            data: (_) => _buildContent(),
          ),
        ),
      ),
    );
  }

  Widget _buildContent() {
    return Column(
      children: [
        // 顶部装饰 — 居中标题 + 装饰横线
        Padding(
          padding: const EdgeInsets.only(top: 20, bottom: 8),
          child: Column(
            children: [
              Text(
                '古  诗  词  签',
                style: Theme.of(context).textTheme.titleMedium?.copyWith(
                      color: Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.6),
                      fontWeight: FontWeight.w400,
                      letterSpacing: 6,
                    ),
              ),
              const SizedBox(height: 8),
              // 渐变细线装饰
              Container(
                width: 60,
                height: 1,
                decoration: BoxDecoration(
                  gradient: LinearGradient(
                    colors: [
                      Theme.of(context).colorScheme.onSurface.withValues(alpha: 0),
                      GuFengColors.cinnabar.withValues(alpha: 0.5),
                      Theme.of(context).colorScheme.onSurface.withValues(alpha: 0),
                    ],
                  ),
                ),
              ),
            ],
          ),
        ),

        Expanded(
          child: AnimatedSwitcher(
            duration: const Duration(milliseconds: 400),
            child: _showResult && _currentLine != null
                ? _buildResult()
                : _buildTube(),
          ),
        ),
      ],
    );
  }

  /// 签筒待抽状态
  Widget _buildTube() {
    return Center(
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          // 签筒
          AnimatedBuilder(
            animation: _tubeShake,
            builder: (_, child) {
              final offset = _tubeShake.status == AnimationStatus.forward ||
                      _tubeShake.status == AnimationStatus.completed
                  ? sin(_tubeShake.value * pi * 6) * 6
                  : 0.0;
              return Transform.translate(
                offset: Offset(offset, 0),
                child: child,
              );
            },
            child: _LotTubeIcon(isShaking: _isDrawing && !_showResult),
          ),

          const SizedBox(height: 36),

          // 提示语 — 增加意境
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 60),
            child: Text(
              '心有所念 · 求一支签',
              textAlign: TextAlign.center,
              style: Theme.of(context).textTheme.bodySmall?.copyWith(
                    color: Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.35),
                    letterSpacing: 3,
                    fontStyle: FontStyle.italic,
                  ),
            ),
          ),

          const SizedBox(height: 28),

          // 签的飞出动画占位
          AnimatedBuilder(
            animation: _signFly,
            builder: (_, child) {
              final dy = (1 - Curves.easeOut.transform(_signFly.value)) * 40;
              final opacity = _signFly.value;
              return Transform.translate(
                offset: Offset(0, dy),
                child: Opacity(
                  opacity: opacity,
                  child: child,
                ),
              );
            },
            child: _currentLine != null
                ? Text(
                    _currentLine!.line,
                    textAlign: TextAlign.center,
                    style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                          color: GuFengColors.cinnabar,
                        ),
                  )
                : const SizedBox.shrink(),
          ),

          const SizedBox(height: 40),

          // 抽签按钮
          if (!_isDrawing)
            InkButton(
              label: '求  签',
              icon: Icons.auto_stories,
              filled: true,
              onTap: _draw,
            ),
        ],
      ),
    );
  }

  /// 签文展示
  Widget _buildResult() {
    final scheme = Theme.of(context).colorScheme;
    final line = _currentLine!;
    final poem = _currentPoem;

    // 名句中实际出现的字词注解 = 诗词级 ∪ 名句级 中文字出现在名句中的
    final notesMap = <String, WordNote>{};
    for (final n in line.notes) {
      notesMap[n.word] = n;
    }
    if (poem != null) {
      for (final n in poem.notes) {
        notesMap.putIfAbsent(n.word, () => n);
      }
    }
    final relevantNotes =
        notesMap.values.where((n) => line.line.contains(n.word)).toList();

    return SingleChildScrollView(
      padding: const EdgeInsets.fromLTRB(28, 8, 28, 24),
      child: Column(
        children: [
          // 名句 — 角框装饰 + 微妙阴影
          Container(
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(8),
              boxShadow: GuFengShadow.soft,
            ),
            child: CornerBorder(
              padding: const EdgeInsets.symmetric(horizontal: 22, vertical: 30),
              child: Text(
                line.line,
                textAlign: TextAlign.center,
                style: Theme.of(context).textTheme.displayMedium?.copyWith(
                      color: GuFengColors.cinnabar,
                      fontSize: 22,
                      height: 1.9,
                    ),
              ),
            ),
          ),

          const SizedBox(height: 24),

          // 出处
          if (poem != null)
            GestureDetector(
              onTap: () => _navigateToDetail(poem),
              child: Container(
                padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 6),
                child: Text(
                  '${poem.dynasty} · ${poem.author}《${poem.title}》',
                  style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                        color: GuFengColors.indigo,
                        decoration: TextDecoration.underline,
                        decorationColor: GuFengColors.indigo.withValues(alpha: 0.35),
                      ),
                ),
              ),
            ),

          const SizedBox(height: 22),

          // 解签卡片（含主题、注解）
          Container(
            width: double.infinity,
            padding: const EdgeInsets.fromLTRB(22, 20, 22, 22),
            decoration: BoxDecoration(
              gradient: LinearGradient(
                begin: Alignment.topLeft,
                end: Alignment.bottomRight,
                colors: [
                  scheme.surface.withValues(alpha: 0.55),
                  scheme.surface.withValues(alpha: 0.25),
                ],
              ),
              borderRadius: BorderRadius.circular(14),
              border: Border.all(
                color: scheme.onSurface.withValues(alpha: 0.06),
              ),
              boxShadow: GuFengShadow.soft,
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    const SealStamp(text: '解', size: 30),
                    const SizedBox(width: 14),
                    Text(
                      '签  解',
                      style: Theme.of(context).textTheme.titleMedium?.copyWith(
                            fontWeight: FontWeight.w500,
                          ),
                    ),
                  ],
                ),
                const SizedBox(height: 16),
                Text(
                  line.explanation,
                  style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                        height: 2.2,
                      ),
                ),

                // 主题标签（移动到签解里面）
                if (line.theme.isNotEmpty) ...[
                  const SizedBox(height: 16),
                  Row(
                    children: [
                      Container(
                        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 5),
                        decoration: BoxDecoration(
                          color: GuFengColors.bamboo.withValues(alpha: 0.1),
                          border: Border.all(
                            color: GuFengColors.bamboo.withValues(alpha: 0.35),
                            width: 0.8,
                          ),
                          borderRadius: BorderRadius.circular(14),
                        ),
                        child: Row(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            Icon(Icons.local_offer_outlined,
                                size: 12, color: GuFengColors.bamboo),
                            const SizedBox(width: 5),
                            Text(
                              line.theme,
                              style: TextStyle(
                                color: GuFengColors.bamboo,
                                fontSize: 12,
                                letterSpacing: 2,
                                fontFamily: 'serif',
                              ),
                            ),
                          ],
                        ),
                      ),
                    ],
                  ),
                ],
              ],
            ),
          ),

          // 字词注解（如有）
          if (relevantNotes.isNotEmpty) ...[
            const SizedBox(height: 20),
            Container(
              width: double.infinity,
              padding: const EdgeInsets.fromLTRB(22, 18, 22, 14),
              decoration: BoxDecoration(
                color: GuFengColors.cinnabar.withValues(alpha: 0.04),
                borderRadius: BorderRadius.circular(14),
                border: Border.all(
                  color: GuFengColors.cinnabar.withValues(alpha: 0.12),
                  width: 0.8,
                ),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    children: [
                      Icon(Icons.translate_outlined,
                          size: 14,
                          color: GuFengColors.cinnabar.withValues(alpha: 0.7)),
                      const SizedBox(width: 8),
                      Text(
                        '字  词',
                        style: TextStyle(
                          color: GuFengColors.cinnabar.withValues(alpha: 0.8),
                          fontSize: 13,
                          letterSpacing: 2,
                          fontFamily: 'serif',
                          fontWeight: FontWeight.w500,
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 14),
                  WordNoteSection(notes: relevantNotes),
                ],
              ),
            ),
          ],

          const SizedBox(height: 32),

          // 操作按钮
          Wrap(
            alignment: WrapAlignment.center,
            spacing: 20,
            runSpacing: 16,
            children: [
              InkButton(
                label: '收  藏',
                icon: Icons.bookmark_outline,
                onTap: () {
                  try {
                    ref.read(collectionProvider.notifier).add(line.id);
                    ScaffoldMessenger.of(context).showSnackBar(
                      SnackBar(
                        content: Text('已收藏「${line.line.substring(0, line.line.length > 10 ? 10 : line.line.length)}…」'),
                        duration: const Duration(seconds: 1),
                        backgroundColor: GuFengColors.cinnabar,
                      ),
                    );
                  } catch (_) {}
                },
              ),
              InkButton(
                label: '再求一签',
                icon: Icons.refresh,
                onTap: _reset,
              ),
            ],
          ),
          const SizedBox(height: 16),
        ],
      ),
    );
  }

  void _navigateToDetail(Poem poem) {
    Navigator.of(context).push(
      MaterialPageRoute(builder: (_) => DetailPage(poem: poem)),
    );
  }
}

/// 签筒图形 — 用 CustomPainter 绘制
class _LotTubeIcon extends StatelessWidget {
  final bool isShaking;
  const _LotTubeIcon({required this.isShaking});

  @override
  Widget build(BuildContext context) {
    return CustomPaint(
      size: const Size(120, 160),
      painter: _LotTubePainter(
        color: Theme.of(context).colorScheme.onSurface,
      ),
    );
  }
}

class _LotTubePainter extends CustomPainter {
  final Color color;
  _LotTubePainter({required this.color});

  @override
  void paint(Canvas canvas, Size size) {
    final paint = Paint()
      ..color = color
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.5;

    final w = size.width;
    final h = size.height;

    // 签筒主体 - 略带弧度的梯形
    final body = Path()
      ..moveTo(w * 0.25, h * 0.2)
      ..lineTo(w * 0.15, h * 0.85)
      ..quadraticBezierTo(w * 0.5, h * 0.92, w * 0.85, h * 0.85)
      ..lineTo(w * 0.75, h * 0.2)
      ..close();
    canvas.drawPath(body, paint);

    // 签筒口
    canvas.drawLine(
      Offset(w * 0.22, h * 0.2),
      Offset(w * 0.78, h * 0.2),
      paint..strokeWidth = 2.5,
    );

    // 签棍们
    final stickPaint = Paint()
      ..color = color
      ..strokeWidth = 1.2
      ..style = PaintingStyle.stroke;

    // 左签
    canvas.drawLine(
      Offset(w * 0.38, h * 0.08),
      Offset(w * 0.35, h * 0.45),
      stickPaint,
    );
    // 中签
    canvas.drawLine(
      Offset(w * 0.5, h * 0.02),
      Offset(w * 0.5, h * 0.48),
      stickPaint,
    );
    // 右签
    canvas.drawLine(
      Offset(w * 0.62, h * 0.06),
      Offset(w * 0.65, h * 0.42),
      stickPaint,
    );

    // 签筒中间装饰带
    final bandPaint = Paint()
      ..color = GuFengColors.cinnabar.withValues(alpha: 0.7)
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.0;
    canvas.drawLine(
      Offset(w * 0.2, h * 0.55),
      Offset(w * 0.8, h * 0.55),
      bandPaint,
    );

    // 印章标记
    final stampPaint = Paint()
      ..color = GuFengColors.cinnabar.withValues(alpha: 0.8)
      ..style = PaintingStyle.fill;
    const stampSize = 10.0;
    final stampRect = RRect.fromRectAndRadius(
      Rect.fromCenter(center: Offset(w * 0.5, h * 0.7), width: stampSize, height: stampSize),
      const Radius.circular(2),
    );
    canvas.drawRRect(stampRect, stampPaint);
  }

  @override
  bool shouldRepaint(covariant _LotTubePainter old) => old.color != color;
}

/// 加载指示
class _LoadingIndicator extends StatelessWidget {
  const _LoadingIndicator();

  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        const CircularProgressIndicator(
          color: GuFengColors.cinnabar,
          strokeWidth: 1.5,
        ),
        const SizedBox(height: 16),
        Text(
          '开光中…',
          style: Theme.of(context).textTheme.bodySmall?.copyWith(
                color: Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.5),
              ),
        ),
      ],
    );
  }
}

