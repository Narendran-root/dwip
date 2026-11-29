import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../providers/api_provider.dart';

class GraphScreen extends ConsumerStatefulWidget {
  const GraphScreen({super.key});

  @override
  ConsumerState<GraphScreen> createState() => _GraphScreenState();
}

class _GraphScreenState extends ConsumerState<GraphScreen> {
  final handle = TextEditingController(text: 'darkvendor');
  final actorType = TextEditingController(text: 'marketplace_vendor');
  final confidence = TextEditingController(text: '0.82');
  Map<String, dynamic>? projection;
  String? error;
  bool loading = false;

  @override
  void dispose() {
    handle.dispose();
    actorType.dispose();
    confidence.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        Text('Actor projection', style: Theme.of(context).textTheme.titleLarge),
        const SizedBox(height: 12),
        TextField(
          controller: handle,
          decoration: const InputDecoration(labelText: 'Actor handle'),
        ),
        TextField(
          controller: actorType,
          decoration: const InputDecoration(labelText: 'Actor type'),
        ),
        TextField(
          controller: confidence,
          keyboardType: TextInputType.number,
          decoration: const InputDecoration(labelText: 'Confidence score'),
        ),
        const SizedBox(height: 12),
        FilledButton.icon(
          onPressed: loading ? null : _submit,
          icon: const Icon(Icons.hub),
          label: const Text('Generate projection'),
        ),
        if (loading) const LinearProgressIndicator(),
        if (error != null)
          Padding(
            padding: const EdgeInsets.only(top: 12),
            child: Text(error!,
                style: TextStyle(color: Theme.of(context).colorScheme.error)),
          ),
        if (projection != null) ...[
          const SizedBox(height: 16),
          Text('Response', style: Theme.of(context).textTheme.titleMedium),
          SelectableText(projection.toString()),
        ],
      ],
    );
  }

  Future<void> _submit() async {
    setState(() {
      loading = true;
      error = null;
    });
    try {
      final result = await ref.read(dwipApiProvider).actorProjection(
            handle: handle.text.trim(),
            actorType: actorType.text.trim(),
            confidenceScore: double.tryParse(confidence.text) ?? 0.0,
          );
      setState(() => projection = result);
    } catch (exception) {
      setState(() => error = exception.toString());
    } finally {
      setState(() => loading = false);
    }
  }
}
