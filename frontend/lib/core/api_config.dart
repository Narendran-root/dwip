class ApiConfig {
  static const baseUrl = String.fromEnvironment(
    'DWIP_API_BASE_URL',
    defaultValue: 'http://localhost:8000/api/v1',
  );
}
