import 'package:dio/dio.dart';

import '../core/api_config.dart';

class ApiClient {
  ApiClient({String? token})
      : dio = Dio(
          BaseOptions(
            baseUrl: ApiConfig.baseUrl,
            headers: token == null ? null : {'Authorization': 'Bearer $token'},
          ),
        );

  final Dio dio;
}
