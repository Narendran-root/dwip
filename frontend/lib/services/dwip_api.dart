import '../models/alert_item.dart';
import '../models/admin_user.dart';
import '../models/audit_event.dart';
import '../models/case_item.dart';
import '../models/dashboard_metrics.dart';
import '../models/intelligence_item.dart';
import '../models/threat.dart';
import 'api_client.dart';

class DwipApi {
  const DwipApi(this.client);

  final ApiClient client;

  Future<List<Threat>> fetchThreats() async {
    final response = await client.dio.get<Map<String, dynamic>>('/threats');
    final items = response.data?['items'] as List<dynamic>? ?? [];
    return items
        .map((item) => Threat.fromJson(item as Map<String, dynamic>))
        .toList();
  }

  Future<List<IntelligenceItem>> fetchIntelligence() async {
    final response =
        await client.dio.get<Map<String, dynamic>>('/intelligence');
    final items = response.data?['items'] as List<dynamic>? ?? [];
    return items
        .map((item) => IntelligenceItem.fromJson(item as Map<String, dynamic>))
        .toList();
  }

  Future<List<AlertItem>> fetchAlerts() async {
    final response = await client.dio.get<List<dynamic>>('/alerts');
    final items = response.data ?? [];
    return items
        .map((item) => AlertItem.fromJson(item as Map<String, dynamic>))
        .toList();
  }

  Future<List<CaseItem>> fetchCases() async {
    final response = await client.dio.get<List<dynamic>>('/cases');
    final items = response.data ?? [];
    return items
        .map((item) => CaseItem.fromJson(item as Map<String, dynamic>))
        .toList();
  }

  Future<DashboardMetrics> fetchDashboardMetrics() async {
    final response =
        await client.dio.get<Map<String, dynamic>>('/analytics/dashboard');
    return DashboardMetrics.fromJson(response.data ?? {});
  }

  Future<void> createThreat({
    required String title,
    required String description,
    required String source,
    required String severity,
    required double confidenceScore,
    required double riskScore,
  }) async {
    await client.dio.post<Map<String, dynamic>>(
      '/threats',
      data: {
        'title': title,
        'description': description,
        'source': source,
        'severity': severity,
        'confidence_score': confidenceScore,
        'risk_score': riskScore,
        'raw_payload': {'source': 'flutter-dashboard'},
      },
    );
  }

  Future<void> createCase({
    required String title,
    required String summary,
    required String priority,
  }) async {
    await client.dio.post<Map<String, dynamic>>(
      '/cases',
      data: {
        'title': title,
        'summary': summary,
        'priority': priority,
        'tags': ['flutter-dashboard'],
      },
    );
  }

  Future<void> updateCaseStatus({
    required String caseId,
    required String status,
  }) async {
    await client.dio.patch<Map<String, dynamic>>(
      '/cases/$caseId',
      data: {'status': status},
    );
  }

  Future<Map<String, dynamic>> analyzeText(String text) async {
    final response = await client.dio.post<Map<String, dynamic>>(
      '/intelligence/analyze',
      data: {'text': text},
    );
    return response.data ?? {};
  }

  Future<void> ingestIntelligence({
    required String rawText,
    required String source,
    String? title,
  }) async {
    await client.dio.post<Map<String, dynamic>>(
      '/intelligence',
      data: {
        'source': source,
        'title': title,
        'raw_text': rawText,
        'threat_metadata': {'source': 'flutter-dashboard'},
      },
    );
  }

  Future<Map<String, dynamic>> actorProjection({
    required String handle,
    required String actorType,
    required double confidenceScore,
  }) async {
    final response = await client.dio.post<Map<String, dynamic>>(
      '/graph/actor-projection',
      data: {
        'handle': handle,
        'actor_type': actorType,
        'confidence_score': confidenceScore,
        'attributes': {
          'source': 'flutter-dashboard',
        },
      },
    );
    return response.data ?? {};
  }

  Future<List<AdminUser>> fetchUsers() async {
    final response = await client.dio.get<List<dynamic>>('/admin/users');
    final items = response.data ?? [];
    return items
        .map((item) => AdminUser.fromJson(item as Map<String, dynamic>))
        .toList();
  }

  Future<void> updateUser({
    required String userId,
    required String role,
    required bool isActive,
  }) async {
    await client.dio.patch<Map<String, dynamic>>(
      '/admin/users/$userId',
      data: {
        'role': role,
        'is_active': isActive,
      },
    );
  }

  Future<List<AuditEvent>> fetchAuditEvents() async {
    final response = await client.dio.get<List<dynamic>>('/admin/audit-events');
    final items = response.data ?? [];
    return items
        .map((item) => AuditEvent.fromJson(item as Map<String, dynamic>))
        .toList();
  }
}
