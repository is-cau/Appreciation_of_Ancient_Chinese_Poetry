import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../shared/models/models.dart';
import '../../shared/providers/repositories.dart';
import '../../core/theme/theme.dart';
import '../../core/theme/decorations.dart';

class DetailPage extends ConsumerWidget {
  final Poem poem;
  final FamousLine? highlight;
  const DetailPage({super.key, required this.poem, this.highlight});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final repo = ref.watch(poemRepositoryProvider).valueOrNull;
    final author = repo?.authorByName(poem.author);
    final relatedLines = repo?.lines.where((l) => l.poemId == poem.id).toList() ?? [];

    // 合并所有注解（诗词级 + 名句级），按 word 去重
    final notesMap = <String, WordNote>{};
    for (final n in poem.notes) {
      notesMap[n.word] = n;
    }
    for (final l in relatedLines) {
      for (final n in l.notes) {
        notesMap.putIfAbsent(n.word, () => n);
      }
    }
    // 仅保留正文中实际出现的词
    final relevantNotes = notesMap.values
        .where((n) => poem.content.contains(n.word))
        .toList();

    return Scaffold(
      appBar: AppBar(
        title: const Text('诗  词'),
        leading: IconButton(
          icon: const Icon(Icons.arrow_back_ios_new, size: 18),
          onPressed: () => Navigator.pop(context),
        ),
      ),
      extendBodyBehindAppBar: true,
      body: PaperBackground(
        child: SafeArea(
          child: SingleChildScrollView(
            padding: const EdgeInsets.fromLTRB(28, 72, 28, 40),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                // 标题区块
                _TitleSection(poem: poem),
                const SizedBox(height: GuFengSpacing.xl),

                // 诗词正文（带角框）
                CornerBorder(
                  padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 36),
                  child: _PoemContent(
                    content: poem.content,
                    highlight: highlight?.line,
                  ),
                ),
                const SizedBox(height: GuFengSpacing.sectionGap),

                // 1. 名句赏析（最先）
                if (relatedLines.isNotEmpty) ...[
                  _SectionHeader(seal: '句', title: '名句赏析'),
                  const SizedBox(height: GuFengSpacing.md),
                  ...relatedLines.map((l) => _LineCard(line: l)),
                  const SizedBox(height: GuFengSpacing.sectionGap),
                ],

                // 2. 作者
                if (author != null) ...[
                  _SectionHeader(seal: '人', title: '作者'),
                  const SizedBox(height: GuFengSpacing.md),
                  _AuthorCard(author: author),
                  const SizedBox(height: GuFengSpacing.sectionGap),
                ],

                // 3. 字词注解
                if (relevantNotes.isNotEmpty) ...[
                  _SectionHeader(seal: '注', title: '字词注解'),
                  const SizedBox(height: GuFengSpacing.md),
                  _ContentCard(
                    child: WordNoteSection(notes: relevantNotes),
                  ),
                  const SizedBox(height: GuFengSpacing.sectionGap),
                ],

                // 4. 白话译文
                if (poem.translation.isNotEmpty) ...[
                  _SectionHeader(seal: '译', title: '白话译文'),
                  const SizedBox(height: GuFengSpacing.md),
                  _ContentCard(child: _ProseText(text: poem.translation)),
                  const SizedBox(height: GuFengSpacing.sectionGap),
                ],

                // 5. 通篇赏析
                if (poem.appreciation.isNotEmpty) ...[
                  _SectionHeader(seal: '赏', title: '通篇赏析'),
                  const SizedBox(height: GuFengSpacing.md),
                  _ContentCard(child: _ProseText(text: poem.appreciation)),
                ],
              ],
            ),
          ),
        ),
      ),
    );
  }
}

class _TitleSection extends StatelessWidget {
  final Poem poem;
  const _TitleSection({required this.poem});

  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        // 标题
        Text(
          poem.title,
          textAlign: TextAlign.center,
          style: Theme.of(context).textTheme.displayMedium?.copyWith(
                fontSize: 24,
                fontWeight: FontWeight.w500,
              ),
        ),
        const SizedBox(height: 12),
        // 朝代 · 作者
        Row(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
              decoration: BoxDecoration(
                color: Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.04),
                borderRadius: BorderRadius.circular(4),
              ),
              child: Text(
                poem.dynasty,
                style: Theme.of(context).textTheme.bodySmall?.copyWith(
                      color: Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.55),
                      letterSpacing: 2,
                    ),
              ),
            ),
            const SizedBox(width: 10),
            Text(
              poem.author,
              style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                    color: GuFengColors.indigo,
                    fontWeight: FontWeight.w500,
                  ),
            ),
          ],
        ),
      ],
    );
  }
}

class _SectionHeader extends StatelessWidget {
  final String seal;
  final String title;
  const _SectionHeader({required this.seal, required this.title});

  @override
  Widget build(BuildContext context) {
    return Row(
      crossAxisAlignment: CrossAxisAlignment.center,
      children: [
        SealStamp(text: seal, size: 30),
        const SizedBox(width: 14),
        Text(
          title,
          style: Theme.of(context).textTheme.titleMedium?.copyWith(
                color: Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.85),
                fontWeight: FontWeight.w500,
              ),
        ),
        Expanded(
          child: Container(
            margin: const EdgeInsets.only(left: 16),
            height: 1,
            decoration: BoxDecoration(
              gradient: LinearGradient(
                colors: [
                  Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.18),
                  Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.0),
                ],
              ),
            ),
          ),
        ),
      ],
    );
  }
}

class _ContentCard extends StatelessWidget {
  final Widget child;
  const _ContentCard({required this.child});

  @override
  Widget build(BuildContext context) {
    return Container(
      width: double.infinity,
      padding: GuFengSpacing.cardPadding,
      decoration: BoxDecoration(
        gradient: LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: [
            Theme.of(context).colorScheme.surface.withValues(alpha: 0.55),
            Theme.of(context).colorScheme.surface.withValues(alpha: 0.25),
          ],
        ),
        borderRadius: BorderRadius.circular(14),
        border: Border.all(
          color: Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.06),
        ),
        boxShadow: GuFengShadow.soft,
      ),
      child: child,
    );
  }
}

class _ProseText extends StatelessWidget {
  final String text;
  const _ProseText({required this.text});

  @override
  Widget build(BuildContext context) {
    // 自动按段落分隔（双换行或单换行）
    final paragraphs = text.split('\n').where((p) => p.trim().isNotEmpty).toList();
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        for (int i = 0; i < paragraphs.length; i++) ...[
          if (i > 0) const SizedBox(height: 10),
          Text(
            paragraphs[i],
            style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                  height: 2.1,
                  fontSize: 14.5,
                ),
          ),
        ],
      ],
    );
  }
}

class _PoemContent extends StatelessWidget {
  final String content;
  final String? highlight;
  const _PoemContent({required this.content, this.highlight});

  @override
  Widget build(BuildContext context) {
    final lines = content.split('\n');
    return Column(
      children: lines.map((line) {
        if (line.trim().isEmpty) return const SizedBox(height: 16);

        final isHighlight = highlight != null && line.contains(highlight!);
        return Padding(
          padding: const EdgeInsets.symmetric(vertical: 5),
          child: Text(
            line,
            textAlign: TextAlign.center,
            style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                  color: isHighlight ? GuFengColors.cinnabar : null,
                  fontWeight: isHighlight ? FontWeight.w500 : null,
                  height: 2.0,
                ),
          ),
        );
      }).toList(),
    );
  }
}

class _LineCard extends StatelessWidget {
  final FamousLine line;
  const _LineCard({required this.line});

  @override
  Widget build(BuildContext context) {
    return Container(
      margin: const EdgeInsets.only(bottom: 14),
      padding: const EdgeInsets.fromLTRB(20, 18, 20, 18),
      decoration: BoxDecoration(
        gradient: LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: [
            Theme.of(context).colorScheme.surface.withValues(alpha: 0.55),
            Theme.of(context).colorScheme.surface.withValues(alpha: 0.25),
          ],
        ),
        borderRadius: const BorderRadius.only(
          topLeft: Radius.circular(4),
          bottomLeft: Radius.circular(4),
          topRight: Radius.circular(14),
          bottomRight: Radius.circular(14),
        ),
        border: Border(
          left: BorderSide(
            color: GuFengColors.cinnabar.withValues(alpha: 0.55),
            width: 2.5,
          ),
        ),
        boxShadow: GuFengShadow.soft,
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            line.line,
            style: Theme.of(context).textTheme.titleMedium?.copyWith(
                  color: GuFengColors.cinnabar,
                  fontSize: 16,
                  height: 1.8,
                ),
          ),
          const SizedBox(height: 12),
          Text(
            line.explanation,
            style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                  height: 2.0,
                ),
          ),
        ],
      ),
    );
  }
}

class _AuthorCard extends StatelessWidget {
  final Author author;
  const _AuthorCard({required this.author});

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: GuFengSpacing.cardPadding,
      decoration: BoxDecoration(
        gradient: LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: [
            Theme.of(context).colorScheme.surface.withValues(alpha: 0.55),
            Theme.of(context).colorScheme.surface.withValues(alpha: 0.25),
          ],
        ),
        borderRadius: BorderRadius.circular(14),
        border: Border.all(
          color: Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.06),
        ),
        boxShadow: GuFengShadow.soft,
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Text(
                author.name,
                style: Theme.of(context).textTheme.titleMedium?.copyWith(
                      color: GuFengColors.indigo,
                      fontSize: 17,
                      fontWeight: FontWeight.w500,
                    ),
              ),
              const SizedBox(width: 10),
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                decoration: BoxDecoration(
                  color: GuFengColors.indigo.withValues(alpha: 0.08),
                  borderRadius: BorderRadius.circular(4),
                ),
                child: Text(
                  author.dynasty,
                  style: Theme.of(context).textTheme.bodySmall?.copyWith(
                        color: GuFengColors.indigo.withValues(alpha: 0.8),
                        letterSpacing: 1.5,
                      ),
                ),
              ),
            ],
          ),
          const SizedBox(height: 12),
          Text(
            author.bio,
            style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                  height: 2.0,
                ),
          ),
        ],
      ),
    );
  }
}
