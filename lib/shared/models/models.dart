class Poem {
  final int id;
  final String title;
  final String author;
  final String dynasty;
  final String content;
  final String type;
  final String translation;
  final String appreciation;
  final List<WordNote> notes;

  const Poem({
    required this.id,
    required this.title,
    required this.author,
    required this.dynasty,
    required this.content,
    required this.type,
    this.translation = '',
    this.appreciation = '',
    this.notes = const [],
  });

  factory Poem.fromJson(Map<String, dynamic> json) => Poem(
        id: json['id'] as int,
        title: json['title'] as String,
        author: json['author'] as String,
        dynasty: json['dynasty'] as String,
        content: json['content'] as String,
        type: json['type'] as String? ?? '诗',
        translation: json['translation'] as String? ?? '',
        appreciation: json['appreciation'] as String? ?? '',
        notes: (json['notes'] as List?)
                ?.map((e) => WordNote.fromJson(e as Map<String, dynamic>))
                .toList() ??
            const [],
      );
}

/// 字词注音/释义
class WordNote {
  final String word;
  final String pinyin;
  final String meaning;

  const WordNote({required this.word, required this.pinyin, this.meaning = ''});

  factory WordNote.fromJson(Map<String, dynamic> json) => WordNote(
        word: json['word'] as String,
        pinyin: json['pinyin'] as String? ?? '',
        meaning: json['meaning'] as String? ?? '',
      );
}

class FamousLine {
  final int id;
  final String line;
  final int poemId;
  final String explanation;
  final String theme;
  final List<WordNote> notes;

  const FamousLine({
    required this.id,
    required this.line,
    required this.poemId,
    required this.explanation,
    required this.theme,
    this.notes = const [],
  });

  factory FamousLine.fromJson(Map<String, dynamic> json) => FamousLine(
        id: json['id'] as int,
        line: json['line'] as String,
        poemId: json['poem_id'] as int,
        explanation: json['explanation'] as String? ?? '',
        theme: json['theme'] as String? ?? '',
        notes: (json['notes'] as List?)
                ?.map((e) => WordNote.fromJson(e as Map<String, dynamic>))
                .toList() ??
            const [],
      );
}

class Author {
  final String name;
  final String dynasty;
  final String bio;

  const Author({required this.name, required this.dynasty, required this.bio});

  factory Author.fromJson(Map<String, dynamic> json) => Author(
        name: json['name'] as String,
        dynasty: json['dynasty'] as String,
        bio: json['bio'] as String? ?? '',
      );
}

class CollectionItem {
  final int lineId;
  final DateTime drawnAt;

  const CollectionItem({required this.lineId, required this.drawnAt});

  Map<String, dynamic> toJson() => {
        'line_id': lineId,
        'drawn_at': drawnAt.toIso8601String(),
      };

  factory CollectionItem.fromJson(Map<String, dynamic> json) => CollectionItem(
        lineId: json['line_id'] as int,
        drawnAt: DateTime.parse(json['drawn_at'] as String),
      );
}
