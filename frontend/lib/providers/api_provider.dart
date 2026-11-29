import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../auth/auth_controller.dart';
import '../services/api_client.dart';
import '../services/dwip_api.dart';

final apiClientProvider = Provider<ApiClient>((ref) {
  final token = ref.watch(authControllerProvider).token;
  return ApiClient(token: token);
});

final dwipApiProvider = Provider<DwipApi>((ref) {
  return DwipApi(ref.watch(apiClientProvider));
});

final threatsProvider =
    FutureProvider((ref) => ref.watch(dwipApiProvider).fetchThreats());
final intelligenceProvider =
    FutureProvider((ref) => ref.watch(dwipApiProvider).fetchIntelligence());
final alertsProvider =
    FutureProvider((ref) => ref.watch(dwipApiProvider).fetchAlerts());
final casesProvider =
    FutureProvider((ref) => ref.watch(dwipApiProvider).fetchCases());
final dashboardMetricsProvider =
    FutureProvider((ref) => ref.watch(dwipApiProvider).fetchDashboardMetrics());
final adminUsersProvider =
    FutureProvider((ref) => ref.watch(dwipApiProvider).fetchUsers());
final auditEventsProvider =
    FutureProvider((ref) => ref.watch(dwipApiProvider).fetchAuditEvents());
