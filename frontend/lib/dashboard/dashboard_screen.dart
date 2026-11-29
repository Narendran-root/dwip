import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../admin/admin_screen.dart';
import '../auth/auth_controller.dart';
import '../alerts/alerts_screen.dart';
import '../analytics/analytics_screen.dart';
import '../cases/cases_screen.dart';
import '../graph/graph_screen.dart';
import '../intelligence/intelligence_screen.dart';
import '../threat_feed/threat_feed_screen.dart';

class DashboardScreen extends ConsumerStatefulWidget {
  const DashboardScreen({super.key});

  @override
  ConsumerState<DashboardScreen> createState() => _DashboardScreenState();
}

class _DashboardScreenState extends ConsumerState<DashboardScreen> {
  int index = 0;

  @override
  Widget build(BuildContext context) {
    final auth = ref.watch(authControllerProvider);
    final isAdmin = auth.role == 'admin';
    final pages = [
      const ThreatFeedScreen(),
      const IntelligenceScreen(),
      const AlertsScreen(),
      const CasesScreen(),
      const GraphScreen(),
      const AnalyticsScreen(),
      if (isAdmin) const AdminScreen(),
    ];
    final destinations = [
      const NavigationRailDestination(
          icon: Icon(Icons.radar), label: Text('Threats')),
      const NavigationRailDestination(
          icon: Icon(Icons.article), label: Text('Intel')),
      const NavigationRailDestination(
          icon: Icon(Icons.warning_amber), label: Text('Alerts')),
      const NavigationRailDestination(
          icon: Icon(Icons.folder_open), label: Text('Cases')),
      const NavigationRailDestination(
          icon: Icon(Icons.hub), label: Text('Graph')),
      const NavigationRailDestination(
          icon: Icon(Icons.query_stats), label: Text('Analytics')),
      if (isAdmin)
        const NavigationRailDestination(
            icon: Icon(Icons.admin_panel_settings), label: Text('Admin')),
    ];
    if (index >= pages.length) {
      index = 0;
    }
    return Scaffold(
      appBar: AppBar(
        title: const Text('DWIP Analyst Console'),
        actions: [
          TextButton.icon(
            onPressed: () => ref.read(authControllerProvider.notifier).logout(),
            icon: const Icon(Icons.logout),
            label: const Text('Logout'),
          ),
        ],
      ),
      body: Row(
        children: [
          NavigationRail(
            selectedIndex: index,
            onDestinationSelected: (value) => setState(() => index = value),
            labelType: NavigationRailLabelType.all,
            destinations: destinations,
          ),
          const VerticalDivider(width: 1),
          Expanded(child: pages[index]),
        ],
      ),
    );
  }
}
