import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../auth/auth_controller.dart';
import '../models/case_item.dart';
import '../providers/api_provider.dart';

class CasesScreen extends ConsumerWidget {
  const CasesScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final cases = ref.watch(casesProvider);
    final canWrite =
        {'analyst', 'admin'}.contains(ref.watch(authControllerProvider).role);
    return Scaffold(
      floatingActionButton: canWrite
          ? FloatingActionButton.extended(
              onPressed: () => _showCreateCaseDialog(context, ref),
              icon: const Icon(Icons.add),
              label: const Text('Case'),
            )
          : null,
      body: cases.when(
        data: (items) => RefreshIndicator(
          onRefresh: () => ref.refresh(casesProvider.future),
          child: ListView.separated(
            padding: const EdgeInsets.all(16),
            itemCount: items.length,
            separatorBuilder: (_, __) => const Divider(height: 1),
            itemBuilder: (context, index) {
              final caseItem = items[index];
              return ListTile(
                leading: const Icon(Icons.folder_open),
                title: Text(caseItem.title),
                subtitle: Text('${caseItem.priority} - ${caseItem.status}'),
                onTap: () => _showCaseDetails(context, ref, caseItem),
              );
            },
          ),
        ),
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (error, _) =>
            Center(child: Text('Could not load cases: $error')),
      ),
    );
  }

  Future<void> _showCreateCaseDialog(
      BuildContext context, WidgetRef ref) async {
    final title = TextEditingController();
    final summary = TextEditingController();
    final priority = TextEditingController(text: 'high');
    await showDialog<void>(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Create case'),
        content: SizedBox(
          width: 420,
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              TextField(
                  controller: title,
                  decoration: const InputDecoration(labelText: 'Title')),
              TextField(
                  controller: summary,
                  decoration: const InputDecoration(labelText: 'Summary')),
              TextField(
                  controller: priority,
                  decoration: const InputDecoration(labelText: 'Priority')),
            ],
          ),
        ),
        actions: [
          TextButton(
              onPressed: () => Navigator.pop(context),
              child: const Text('Cancel')),
          FilledButton(
            onPressed: () async {
              await ref.read(dwipApiProvider).createCase(
                    title: title.text,
                    summary: summary.text,
                    priority: priority.text,
                  );
              ref.invalidate(casesProvider);
              if (context.mounted) Navigator.pop(context);
            },
            child: const Text('Create'),
          ),
        ],
      ),
    );
  }

  Future<void> _showCaseDetails(
      BuildContext context, WidgetRef ref, CaseItem caseItem) async {
    await showDialog<void>(
      context: context,
      builder: (context) => AlertDialog(
        title: Text(caseItem.title),
        content: SizedBox(
          width: 520,
          child: SingleChildScrollView(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              mainAxisSize: MainAxisSize.min,
              children: [
                Text('Status: ${caseItem.status}'),
                Text('Priority: ${caseItem.priority}'),
                const SizedBox(height: 12),
                Text(caseItem.summary),
                const SizedBox(height: 12),
                Text(
                    'Tags: ${caseItem.tags.isEmpty ? 'none' : caseItem.tags.join(', ')}'),
                const SizedBox(height: 12),
                SelectableText('Linked items: ${caseItem.linkedItems}'),
              ],
            ),
          ),
        ),
        actions: [
          TextButton(
            onPressed: () async {
              await ref.read(dwipApiProvider).updateCaseStatus(
                    caseId: caseItem.id,
                    status: 'in_review',
                  );
              ref.invalidate(casesProvider);
              if (context.mounted) Navigator.pop(context);
            },
            child: const Text('Mark in review'),
          ),
          TextButton(
            onPressed: () async {
              await ref.read(dwipApiProvider).updateCaseStatus(
                    caseId: caseItem.id,
                    status: 'closed',
                  );
              ref.invalidate(casesProvider);
              if (context.mounted) Navigator.pop(context);
            },
            child: const Text('Close case'),
          ),
          FilledButton(
            onPressed: () => Navigator.pop(context),
            child: const Text('Done'),
          ),
        ],
      ),
    );
  }
}
