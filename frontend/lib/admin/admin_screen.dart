import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../providers/api_provider.dart';

class AdminScreen extends ConsumerWidget {
  const AdminScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final users = ref.watch(adminUsersProvider);
    final audit = ref.watch(auditEventsProvider);
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        Text('Users', style: Theme.of(context).textTheme.titleLarge),
        users.when(
          data: (items) => Column(
            children: [
              for (final user in items)
                ListTile(
                  leading:
                      Icon(user.isActive ? Icons.verified_user : Icons.block),
                  title: Text(user.email),
                  subtitle: Text('${user.fullName} - ${user.role}'),
                  trailing: PopupMenuButton<String>(
                    onSelected: (role) async {
                      await ref.read(dwipApiProvider).updateUser(
                            userId: user.id,
                            role: role,
                            isActive: user.isActive,
                          );
                      ref.invalidate(adminUsersProvider);
                      ref.invalidate(auditEventsProvider);
                    },
                    itemBuilder: (_) => const [
                      PopupMenuItem(value: 'viewer', child: Text('Viewer')),
                      PopupMenuItem(value: 'analyst', child: Text('Analyst')),
                      PopupMenuItem(value: 'admin', child: Text('Admin')),
                    ],
                  ),
                ),
            ],
          ),
          loading: () => const LinearProgressIndicator(),
          error: (error, _) => Text('Could not load users: $error'),
        ),
        const SizedBox(height: 24),
        Text('Audit events', style: Theme.of(context).textTheme.titleLarge),
        audit.when(
          data: (items) => Column(
            children: [
              for (final event in items)
                ListTile(
                  leading: const Icon(Icons.history),
                  title: Text(event.action),
                  subtitle: Text(
                      '${event.resourceType} - ${event.resourceId ?? 'n/a'}'),
                ),
            ],
          ),
          loading: () => const LinearProgressIndicator(),
          error: (error, _) => Text('Could not load audit events: $error'),
        ),
      ],
    );
  }
}
