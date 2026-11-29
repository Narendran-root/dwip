class CaseItem {
  const CaseItem({
    required this.id,
    required this.title,
    required this.summary,
    required this.priority,
    required this.status,
    required this.tags,
    required this.linkedItems,
  });

  final String id;
  final String title;
  final String summary;
  final String priority;
  final String status;
  final List<String> tags;
  final Map<String, dynamic> linkedItems;

  factory CaseItem.fromJson(Map<String, dynamic> json) {
    return CaseItem(
      id: json['id'] as String,
      title: json['title'] as String,
      summary: json['summary'] as String,
      priority: json['priority'] as String,
      status: json['status'] as String,
      tags: (json['tags'] as List<dynamic>? ?? []).cast<String>(),
      linkedItems: (json['linked_items'] as Map<String, dynamic>?) ?? {},
    );
  }
}
