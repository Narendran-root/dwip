import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../providers/api_provider.dart';

class AlertsScreen extends ConsumerWidget {
  const AlertsScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final alerts = ref.watch(alertsProvider);
    return alerts.when(
      data: (items) => RefreshIndicator(
        onRefresh: () => ref.refresh(alertsProvider.future),
        child: ListView.separated(
          padding: const EdgeInsets.all(16),
          itemCount: items.length,
          separatorBuilder: (_, __) => const Divider(height: 1),
          itemBuilder: (context, index) {
            final alert = items[index];
            return ListTile(
              leading: const Icon(Icons.warning_amber),
              title: Text(alert.title),
              subtitle: Text('${alert.severity} · ${alert.status}'),
              trailing: Text(alert.score.toStringAsFixed(1)),
            );
          },
        ),
      ),
      loading: () => const Center(child: CircularProgressIndicator()),
      error: (error, _) => Center(child: Text('Could not load alerts: $error')),
    );
  }
}
