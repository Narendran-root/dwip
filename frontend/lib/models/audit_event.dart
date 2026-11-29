class AuditEvent {
  const AuditEvent({
    required this.id,
    required this.action,
    required this.resourceType,
    required this.resourceId,
    required this.actorId,
  });

  final String id;
  final String action;
  final String resourceType;
  final String? resourceId;
  final String? actorId;

  factory AuditEvent.fromJson(Map<String, dynamic> json) {
    return AuditEvent(
      id: json['id'] as String,
      action: json['action'] as String,
      resourceType: json['resource_type'] as String,
      resourceId: json['resource_id'] as String?,
      actorId: json['actor_id'] as String?,
    );
  }
}
