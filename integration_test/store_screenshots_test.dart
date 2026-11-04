import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:rhythm_workshop/app.dart';
import 'package:rhythm_workshop/audio/audio_engine.dart';
import 'package:rhythm_workshop/screens/home_screen.dart';
import 'package:rhythm_workshop/settings/game_settings.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// Store screenshots on a device (run once per screen size), not a test of behaviour.
/// flutter drive --driver=test_driver/screenshot_driver.dart --target=integration_test/store_screenshots_test.dart
void main() {
  final binding = IntegrationTestWidgetsFlutterBinding.ensureInitialized();

  Future<void> wait(WidgetTester tester, double seconds) async {
    final end = DateTime.now().add(Duration(milliseconds: (seconds * 1000).round()));
    while (DateTime.now().isBefore(end)) {
      await tester.pump(const Duration(milliseconds: 16));
      await Future<void>.delayed(const Duration(milliseconds: 16));
    }
  }

  Future<void> waitFor(WidgetTester tester, Finder f) async {
    for (var i = 0; i < 300 && f.evaluate().isEmpty; i++) {
      await wait(tester, 0.1);
    }
    expect(f, findsWidgets);
  }

  Future<void> tapKey(WidgetTester tester, String key) async {
    await waitFor(tester, find.byKey(ValueKey(key)));
    await tester.tap(find.byKey(ValueKey(key)).first);
    await wait(tester, 1.0);
  }

  Future<void> openWorld(WidgetTester tester, int w) async {
    await waitFor(tester, find.byKey(const ValueKey('world-list')));
    final row = find.descendant(of: find.byKey(const ValueKey('world-list')), matching: find.byType(Scrollable));
    await tester.scrollUntilVisible(find.byKey(ValueKey('world-$w')), 150, scrollable: row);
    await wait(tester, 0.5);
    await tester.tap(find.byKey(ValueKey('world-$w')));
    await wait(tester, 1.0);
  }

  Future<void> home(WidgetTester tester) async {
    tester.state<NavigatorState>(find.byType(Navigator)).popUntil((r) => r.isFirst);
    await waitFor(tester, find.byType(HomeScreen));
    await wait(tester, 1.0);
  }

  Future<void> playLevel(WidgetTester tester, int world, String id, String shot) async {
    await home(tester);
    await tapKey(tester, 'play');
    await openWorld(tester, world);
    await tapKey(tester, 'level-$id');
    await wait(tester, 9); // a few toys on the belt, Pip has pointed at the bins
    await binding.takeScreenshot(shot);
  }

  testWidgets('store screenshots', (tester) async {
    // A child part-way through: some stars on the pickers and stickers in the album.
    SharedPreferences.setMockInitialValues({
      for (final id in ['colour_01', 'colour_02', 'size_01', 'shape_01', 'food_01', 'count_01', 'count_02',
        'animals_01', 'animals_02', 'vehicles_01', 'opposites_01', 'music_01'])
        'stars.$id': 3,
    });
    final settings = await GameSettings.load();
    await tester.pumpWidget(RhythmWorkshopApp(services: AppServices(settings: settings, audio: SoloudAudioEngine(settings))));
    await binding.convertFlutterSurfaceToImage();
    await waitFor(tester, find.byType(HomeScreen));
    await wait(tester, 2);
    await binding.takeScreenshot('01-home');

    await tapKey(tester, 'play');
    final row = find.descendant(of: find.byKey(const ValueKey('world-list')), matching: find.byType(Scrollable));
    // Scroll to the end so the new worlds 6-9 fill the frame (world 7 alone can stop off-screen).
    await tester.scrollUntilVisible(find.byKey(const ValueKey('world-9')), 150, scrollable: row);
    await tester.drag(row, const Offset(-600, 0));
    await wait(tester, 1);
    await binding.takeScreenshot('02-worlds');

    await playLevel(tester, 6, 'animals_03', '03-animals');
    await playLevel(tester, 8, 'opposites_03', '04-opposites');
    await playLevel(tester, 9, 'music_03', '05-music');

    await home(tester);
    await tapKey(tester, 'album');
    await wait(tester, 4);
    await binding.takeScreenshot('06-album');
  });
}
