class AlertItem {
  const AlertItem({
    required this.id,
    required this.title,
    required this.severity,
    required this.score,
    required this.status,
  });

  final String id;
  final String title;
  final String severity;
  final double score;
  final String status;

  factory AlertItem.fromJson(Map<String, dynamic> json) {
    return AlertItem(
      id: json['id'] as String,
      title: json['title'] as String,
      severity: json['severity'] as String,
      score: (json['score'] as num).toDouble(),
      status: json['status'] as String,
    );
  }
}
