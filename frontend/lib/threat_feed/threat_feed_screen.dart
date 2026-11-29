import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../auth/auth_controller.dart';
import '../providers/api_provider.dart';

class ThreatFeedScreen extends ConsumerWidget {
  const ThreatFeedScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final threats = ref.watch(threatsProvider);
    final canWrite =
        {'analyst', 'admin'}.contains(ref.watch(authControllerProvider).role);
    return Scaffold(
      floatingActionButton: canWrite
          ? FloatingActionButton.extended(
              onPressed: () => _showCreateThreatDialog(context, ref),
              icon: const Icon(Icons.add),
              label: const Text('Threat'),
            )
          : null,
      body: threats.when(
        data: (items) => RefreshIndicator(
          onRefresh: () => ref.refresh(threatsProvider.future),
          child: ListView.separated(
            padding: const EdgeInsets.all(16),
            itemCount: items.length,
            separatorBuilder: (_, __) => const Divider(height: 1),
            itemBuilder: (context, index) {
              final threat = items[index];
              return ListTile(
                leading: const Icon(Icons.radar),
                title: Text(threat.title),
                subtitle: Text('Severity: ${threat.severity}'),
                trailing: Text(threat.riskScore.toStringAsFixed(1)),
              );
            },
          ),
        ),
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (error, _) =>
            Center(child: Text('Could not load threats: $error')),
      ),
    );
  }

  Future<void> _showCreateThreatDialog(
      BuildContext context, WidgetRef ref) async {
    final title = TextEditingController();
    final description = TextEditingController();
    final source = TextEditingController(text: 'manual');
    final risk = TextEditingController(text: '70');
    await showDialog<void>(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Create threat'),
        content: SizedBox(
          width: 420,
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              TextField(
                  controller: title,
                  decoration: const InputDecoration(labelText: 'Title')),
              TextField(
                  controller: description,
                  decoration: const InputDecoration(labelText: 'Description')),
              TextField(
                  controller: source,
                  decoration: const InputDecoration(labelText: 'Source')),
              TextField(
                  controller: risk,
                  decoration: const InputDecoration(labelText: 'Risk score')),
            ],
          ),
        ),
        actions: [
          TextButton(
              onPressed: () => Navigator.pop(context),
              child: const Text('Cancel')),
          FilledButton(
            onPressed: () async {
              await ref.read(dwipApiProvider).createThreat(
                    title: title.text,
                    description: description.text,
                    source: source.text,
                    severity: 'high',
                    confidenceScore: 0.8,
                    riskScore: double.tryParse(risk.text) ?? 0,
                  );
              ref.invalidate(threatsProvider);
              if (context.mounted) Navigator.pop(context);
            },
            child: const Text('Create'),
          ),
        ],
      ),
    );
  }
}
