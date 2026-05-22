import 'dart:convert';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../models/models.dart';

class PoemRepository {
  PoemRepository._(this._poems, this._lines, this._authors, this._poemById);

  final List<Poem> _poems;
  final List<FamousLine> _lines;
  final List<Author> _authors;
  final Map<int, Poem> _poemById;

  List<Poem> get poems => _poems;
  List<FamousLine> get lines => _lines;
  List<Author> get authors => _authors;

  Poem? poemById(int id) => _poemById[id];

  FamousLine? lineById(int id) {
    for (final l in _lines) {
      if (l.id == id) return l;
    }
    return null;
  }

  Author? authorByName(String name) {
    for (final a in _authors) {
      if (a.name == name) return a;
    }
    return null;
  }

  static Future<PoemRepository> load() async {
    final poemsStr = await rootBundle.loadString('assets/data/poems.json');
    final linesStr = await rootBundle.loadString('assets/data/famous_lines.json');
    final authorsStr = await rootBundle.loadString('assets/data/authors.json');

    final poems = (json.decode(poemsStr) as List)
        .map((e) => Poem.fromJson(e as Map<String, dynamic>))
        .toList();
    final lines = (json.decode(linesStr) as List)
        .map((e) => FamousLine.fromJson(e as Map<String, dynamic>))
        .toList();
    final authors = (json.decode(authorsStr) as List)
        .map((e) => Author.fromJson(e as Map<String, dynamic>))
        .toList();

    final map = {for (final p in poems) p.id: p};
    return PoemRepository._(poems, lines, authors, map);
  }
}

final poemRepositoryProvider = FutureProvider<PoemRepository>((ref) {
  return PoemRepository.load();
});

/// 收藏存储 — prefs 可空，未就绪时读写都是 no-op。
class CollectionStore {
  CollectionStore(this._prefs);
  static const _key = 'collection_v1';
  final SharedPreferences? _prefs;

  List<CollectionItem> load() {
    final prefs = _prefs;
    if (prefs == null) return [];
    final raw = prefs.getString(_key);
    if (raw == null || raw.isEmpty) return [];
    final list = json.decode(raw) as List;
    return list
        .map((e) => CollectionItem.fromJson(e as Map<String, dynamic>))
        .toList();
  }

  Future<void> save(List<CollectionItem> items) async {
    final prefs = _prefs;
    if (prefs == null) return;
    await prefs.setString(_key, json.encode(items.map((e) => e.toJson()).toList()));
  }
}

final sharedPrefsProvider = FutureProvider<SharedPreferences>((ref) {
  return SharedPreferences.getInstance();
});

class CollectionNotifier extends StateNotifier<List<CollectionItem>> {
  CollectionNotifier(this._store) : super(_store.load());
  final CollectionStore _store;

  bool isCollected(int lineId) => state.any((e) => e.lineId == lineId);

  Future<void> add(int lineId) async {
    if (isCollected(lineId)) return;
    final next = [...state, CollectionItem(lineId: lineId, drawnAt: DateTime.now())];
    state = next;
    await _store.save(next);
  }

  Future<void> remove(int lineId) async {
    final next = state.where((e) => e.lineId != lineId).toList();
    state = next;
    await _store.save(next);
  }
}

/// prefs 未就绪时也能正常使用：读到空列表，写入暂时丢失。
/// 当 prefs 加载完成后 provider 会重建，自动切到持久化版本。
final collectionProvider =
    StateNotifierProvider<CollectionNotifier, List<CollectionItem>>((ref) {
  final prefs = ref.watch(sharedPrefsProvider).valueOrNull;
  return CollectionNotifier(CollectionStore(prefs));
});
