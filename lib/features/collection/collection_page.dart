import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../shared/models/models.dart';
import '../../shared/providers/repositories.dart';
import '../../core/theme/theme.dart';
import '../../core/theme/decorations.dart';
import '../detail/detail_page.dart';

class CollectionPage extends ConsumerStatefulWidget {
  const CollectionPage({super.key});

  @override
  ConsumerState<CollectionPage> createState() => _CollectionPageState();
}

class _CollectionPageState extends ConsumerState<CollectionPage> {
  String? _filterDynasty;
  String? _filterAuthor;

  @override
  Widget build(BuildContext context) {
    final repoAsync = ref.watch(poemRepositoryProvider);
    final items = ref.watch(collectionProvider);

    return Scaffold(
      appBar: AppBar(
        title: const Text('书  签'),
      ),
      extendBodyBehindAppBar: true,
      body: PaperBackground(
        child: SafeArea(
          child: repoAsync.when(
            loading: () => const Center(child: CircularProgressIndicator(color: GuFengColors.cinnabar)),
            error: (e, _) => Center(child: Text('加载失败: $e')),
            data: (repo) => _buildBody(repo, items),
          ),
        ),
      ),
    );
  }

  Widget _buildBody(PoemRepository repo, List<CollectionItem> items) {
    if (items.isEmpty) {
      return Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(Icons.auto_stories, size: 52,
                color: GuFengColors.cinnabar.withValues(alpha: 0.25)),
            const SizedBox(height: 20),
            Text(
              '尚无收藏',
              style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                    color: Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.4),
                    letterSpacing: 2,
                  ),
            ),
            const SizedBox(height: 8),
            Text(
              '求签后点击收藏即可保存',
              style: Theme.of(context).textTheme.bodySmall?.copyWith(
                    color: Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.28),
                  ),
            ),
          ],
        ),
      );
    }

    // 构建筛选数据
    final poemCache = <int, Poem>{};
    for (final item in items) {
      final line = repo.lineById(item.lineId);
      if (line != null) {
        final poem = repo.poemById(line.poemId);
        if (poem != null) poemCache[item.lineId] = poem;
      }
    }

    // 可选朝代列表
    final dynasties = poemCache.values.map((p) => p.dynasty).toSet().toList()..sort();
    // 可选作者列表
    final authors = poemCache.values.map((p) => p.author).toSet().toList()..sort();

    // 筛选
    var filtered = items.where((item) {
      final poem = poemCache[item.lineId];
      if (poem == null) return false;
      if (_filterDynasty != null && poem.dynasty != _filterDynasty) return false;
      if (_filterAuthor != null && poem.author != _filterAuthor) return false;
      return true;
    }).toList();

    // 按时间倒序
    filtered.sort((a, b) => b.drawnAt.compareTo(a.drawnAt));

    return Column(
      children: [
        // 筛选栏
        _FilterBar(
          dynasties: dynasties,
          authors: authors,
          selectedDynasty: _filterDynasty,
          selectedAuthor: _filterAuthor,
          onDynastyChanged: (v) => setState(() => _filterDynasty = v),
          onAuthorChanged: (v) => setState(() => _filterAuthor = v),
        ),

        // 列表
        Expanded(
          child: ListView.separated(
            padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 8),
            itemCount: filtered.length,
            separatorBuilder: (_, __) => const SizedBox(height: 8),
            itemBuilder: (_, index) {
              final item = filtered[index];
              final line = repo.lineById(item.lineId);
              final poem = poemCache[item.lineId];
              if (line == null || poem == null) return const SizedBox.shrink();
              return _CollectionCard(
                line: line,
                poem: poem,
                drawnAt: item.drawnAt,
                onTap: () => Navigator.push(
                  context,
                  MaterialPageRoute(builder: (_) => DetailPage(poem: poem, highlight: line)),
                ),
                onRemove: () {
                  ref.read(collectionProvider.notifier).remove(line.id);
                },
              );
            },
          ),
        ),
      ],
    );
  }
}

class _FilterBar extends StatelessWidget {
  final List<String> dynasties;
  final List<String> authors;
  final String? selectedDynasty;
  final String? selectedAuthor;
  final ValueChanged<String?> onDynastyChanged;
  final ValueChanged<String?> onAuthorChanged;

  const _FilterBar({
    required this.dynasties,
    required this.authors,
    this.selectedDynasty,
    this.selectedAuthor,
    required this.onDynastyChanged,
    required this.onAuthorChanged,
  });

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      child: Row(
        children: [
          // 朝代筛选
          Expanded(
            child: _FilterChip(
              label: selectedDynasty ?? '全部朝代',
              items: dynasties,
              selectedItem: selectedDynasty,
              onChanged: onDynastyChanged,
            ),
          ),
          const SizedBox(width: 12),
          // 作者筛选
          Expanded(
            child: _FilterChip(
              label: selectedAuthor ?? '全部诗人',
              items: authors,
              selectedItem: selectedAuthor,
              onChanged: onAuthorChanged,
            ),
          ),
        ],
      ),
    );
  }
}

class _FilterChip extends StatelessWidget {
  final String label;
  final List<String> items;
  final String? selectedItem;
  final ValueChanged<String?> onChanged;

  const _FilterChip({
    required this.label,
    required this.items,
    this.selectedItem,
    required this.onChanged,
  });

  @override
  Widget build(BuildContext context) {
    return PopupMenuButton<String>(
      onSelected: (v) => onChanged(v == '__all__' ? null : v),
      offset: const Offset(0, 36),
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(4)),
      color: Theme.of(context).colorScheme.surface,
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
        decoration: BoxDecoration(
          border: Border.all(
            color: Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.25),
          ),
          borderRadius: BorderRadius.circular(2),
        ),
        child: Row(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Flexible(
              child: Text(
                label,
                overflow: TextOverflow.ellipsis,
                style: TextStyle(
                  fontSize: 13,
                  color: selectedItem != null ? GuFengColors.cinnabar : null,
                  letterSpacing: 1.5,
                  fontFamily: 'serif',
                ),
              ),
            ),
            const SizedBox(width: 4),
            Icon(Icons.unfold_more, size: 16, color: Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.4)),
          ],
        ),
      ),
      itemBuilder: (_) => [
        PopupMenuItem(value: '__all__', child: Text('全部', style: TextStyle(fontFamily: 'serif', letterSpacing: 1.5))),
        ...items.map((d) => PopupMenuItem(
              value: d,
              child: Text(
                d,
                style: TextStyle(
                  fontFamily: 'serif',
                  letterSpacing: 1.5,
                  color: d == selectedItem ? GuFengColors.cinnabar : null,
                ),
              ),
            )),
      ],
    );
  }
}

class _CollectionCard extends StatelessWidget {
  final FamousLine line;
  final Poem poem;
  final DateTime drawnAt;
  final VoidCallback onTap;
  final VoidCallback onRemove;

  const _CollectionCard({
    required this.line,
    required this.poem,
    required this.drawnAt,
    required this.onTap,
    required this.onRemove,
  });

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        padding: const EdgeInsets.all(18),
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
              color: GuFengColors.cinnabar.withValues(alpha: 0.6),
              width: 2.5,
            ),
          ),
          boxShadow: GuFengShadow.soft,
        ),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    line.line,
                    style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                          color: GuFengColors.cinnabar,
                          fontSize: 16,
                        ),
                  ),
                  const SizedBox(height: 8),
                  Text(
                    '${poem.dynasty} · ${poem.author}《${poem.title}》',
                    style: Theme.of(context).textTheme.bodySmall,
                  ),
                  const SizedBox(height: 4),
                  Text(
                    '${drawnAt.month}月${drawnAt.day}日 收藏',
                    style: Theme.of(context).textTheme.bodySmall?.copyWith(
                          color: Theme.of(context).colorScheme.onSurface.withValues(alpha: 0.3),
                        ),
                  ),
                ],
              ),
            ),
            IconButton(
              icon: Icon(
                Icons.bookmark,
                color: GuFengColors.cinnabar,
                size: 22,
              ),
              onPressed: onRemove,
              padding: EdgeInsets.zero,
              constraints: const BoxConstraints(),
            ),
          ],
        ),
      ),
    );
  }
}
