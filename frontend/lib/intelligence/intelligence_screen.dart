import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../auth/auth_controller.dart';
import '../providers/api_provider.dart';

class IntelligenceScreen extends ConsumerWidget {
  const IntelligenceScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final intelligence = ref.watch(intelligenceProvider);
    final canWrite =
        {'analyst', 'admin'}.contains(ref.watch(authControllerProvider).role);
    return Scaffold(
      floatingActionButton: canWrite
          ? Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                FloatingActionButton.extended(
                  heroTag: 'analyze',
                  onPressed: () => _showAnalyzeDialog(context, ref),
                  icon: const Icon(Icons.psychology),
                  label: const Text('Analyze'),
                ),
                const SizedBox(height: 8),
                FloatingActionButton.extended(
                  heroTag: 'ingest',
                  onPressed: () => _showIngestDialog(context, ref),
                  icon: const Icon(Icons.add),
                  label: const Text('Intel'),
                ),
              ],
            )
          : null,
      body: intelligence.when(
        data: (items) => RefreshIndicator(
          onRefresh: () => ref.refresh(intelligenceProvider.future),
          child: ListView.separated(
            padding: const EdgeInsets.all(16),
            itemCount: items.length,
            separatorBuilder: (_, __) => const Divider(height: 1),
            itemBuilder: (context, index) {
              final item = items[index];
              return ListTile(
                leading: const Icon(Icons.article),
                title: Text(item.rawText,
                    maxLines: 1, overflow: TextOverflow.ellipsis),
                subtitle: Text('${item.source} - ${item.status}'),
                trailing: Text(item.riskScore.toStringAsFixed(1)),
              );
            },
          ),
        ),
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (error, _) =>
            Center(child: Text('Could not load intelligence: $error')),
      ),
    );
  }

  Future<void> _showAnalyzeDialog(BuildContext context, WidgetRef ref) async {
    final text = TextEditingController();
    Map<String, dynamic>? result;
    await showDialog<void>(
      context: context,
      builder: (context) => StatefulBuilder(
        builder: (context, setState) => AlertDialog(
          title: const Text('Analyze text with model'),
          content: SizedBox(
            width: 520,
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                TextField(
                  controller: text,
                  minLines: 4,
                  maxLines: 7,
                  decoration:
                      const InputDecoration(labelText: 'Raw intelligence text'),
                ),
                if (result != null) SelectableText(result.toString()),
              ],
            ),
          ),
          actions: [
            TextButton(
                onPressed: () => Navigator.pop(context),
                child: const Text('Close')),
            FilledButton(
              onPressed: () async {
                final response =
                    await ref.read(dwipApiProvider).analyzeText(text.text);
                setState(() => result = response);
              },
              child: const Text('Analyze'),
            ),
          ],
        ),
      ),
    );
  }

  Future<void> _showIngestDialog(BuildContext context, WidgetRef ref) async {
    final text = TextEditingController();
    final source = TextEditingController(text: 'manual');
    await showDialog<void>(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Ingest and score intelligence'),
        content: SizedBox(
          width: 520,
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              TextField(
                  controller: source,
                  decoration: const InputDecoration(labelText: 'Source')),
              TextField(
                controller: text,
                minLines: 4,
                maxLines: 7,
                decoration:
                    const InputDecoration(labelText: 'Raw intelligence text'),
              ),
            ],
          ),
        ),
        actions: [
          TextButton(
              onPressed: () => Navigator.pop(context),
              child: const Text('Cancel')),
          FilledButton(
            onPressed: () async {
              await ref
                  .read(dwipApiProvider)
                  .ingestIntelligence(rawText: text.text, source: source.text);
              ref.invalidate(intelligenceProvider);
              ref.invalidate(alertsProvider);
              if (context.mounted) Navigator.pop(context);
            },
            child: const Text('Ingest'),
          ),
        ],
      ),
    );
  }
}
