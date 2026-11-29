class IntelligenceItem {
  const IntelligenceItem({
    required this.id,
    required this.source,
    required this.rawText,
    required this.riskScore,
    required this.status,
  });

  final String id;
  final String source;
  final String rawText;
  final double riskScore;
  final String status;

  factory IntelligenceItem.fromJson(Map<String, dynamic> json) {
    return IntelligenceItem(
      id: json['id'] as String,
      source: json['source'] as String,
      rawText: json['raw_text'] as String,
      riskScore: (json['risk_score'] as num).toDouble(),
      status: json['status'] as String,
    );
  }
}
