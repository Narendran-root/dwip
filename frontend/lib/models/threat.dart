class Threat {
  const Threat({
    required this.id,
    required this.title,
    required this.severity,
    required this.riskScore,
  });

  final String id;
  final String title;
  final String severity;
  final double riskScore;

  factory Threat.fromJson(Map<String, dynamic> json) {
    return Threat(
      id: json['id'] as String,
      title: json['title'] as String,
      severity: json['severity'] as String,
      riskScore: (json['risk_score'] as num).toDouble(),
    );
  }
}
