import 'dart:io';

import 'package:integration_test/integration_test_driver_extended.dart';

/// Saves each `binding.takeScreenshot(name)` as `$RW_SHOT_DIR/name.png`.
Future<void> main() => integrationDriver(
      onScreenshot: (name, bytes, [args]) async {
        final dir = Platform.environment['RW_SHOT_DIR'] ?? 'store-assets/screenshots-tablet';
        File('$dir/$name.png')
          ..createSync(recursive: true)
          ..writeAsBytesSync(bytes);
        return true;
      },
    );
