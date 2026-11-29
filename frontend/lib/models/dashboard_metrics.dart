class DashboardMetrics {
  const DashboardMetrics({
    required this.openAlerts,
    required this.activeCases,
    required this.highRiskThreats,
    required this.processedIntelligence,
    required this.averageRiskScore,
  });

  final int openAlerts;
  final int activeCases;
  final int highRiskThreats;
  final int processedIntelligence;
  final double averageRiskScore;

  factory DashboardMetrics.fromJson(Map<String, dynamic> json) {
    return DashboardMetrics(
      openAlerts: json['open_alerts'] as int,
      activeCases: json['active_cases'] as int,
      highRiskThreats: json['high_risk_threats'] as int,
      processedIntelligence: json['processed_intelligence'] as int,
      averageRiskScore: (json['average_risk_score'] as num).toDouble(),
    );
  }
}
