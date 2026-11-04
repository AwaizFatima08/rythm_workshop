import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:rhythm_workshop/app.dart';
import 'package:rhythm_workshop/game/workshop_game.dart';
import 'package:rhythm_workshop/screens/gameplay_screen.dart';
import 'package:rhythm_workshop/screens/goodnight_screen.dart';
import 'package:rhythm_workshop/screens/home_screen.dart';
import 'package:rhythm_workshop/screens/level_picker_screen.dart';
import 'package:rhythm_workshop/screens/parent_settings_screen.dart';
import 'package:rhythm_workshop/screens/reward_screen.dart';
import 'package:rhythm_workshop/screens/sticker_album_screen.dart';
import 'package:rhythm_workshop/screens/world_picker_screen.dart';
import 'package:rhythm_workshop/settings/game_settings.dart';
import 'package:rhythm_workshop/widgets/keep_awake.dart';
import 'package:rhythm_workshop/widgets/parental_gate.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'test_helpers.dart';

Future<AppServices> pumpApp(WidgetTester tester, {Widget home = const HomeScreen(), Size size = const Size(800, 360)}) async {
  SharedPreferences.setMockInitialValues({});
  tester.view.physicalSize = size;
  tester.view.devicePixelRatio = 1;
  addTearDown(tester.view.reset);
  final services = AppServices(settings: await GameSettings.load(), audio: ManualClockAudio());
  await tester.runAsync(services.levels.load);
  await tester.pumpWidget(RhythmWorkshopApp(services: services, home: home));
  await tester.pump();
  return services;
}

/// Lets real-async image decoding finish, then settles animations.
Future<void> settle(WidgetTester tester) async {
  for (var i = 0; i < 6; i++) {
    await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 30)));
    await tester.pump(const Duration(milliseconds: 400));
  }
}

void main() {
  // 703x320: Oppo CPH2743 with a large display size; 753x339: Galaxy A12; 1280x800: tablet.
  for (final size in const [Size(703, 320), Size(753, 339), Size(1280, 800)]) {
    testWidgets('every child screen lays out without overflow at ${size.width.toInt()}x${size.height.toInt()}',
        (tester) async {
      final level = loadLevel('colour_03');
      for (final home in <Widget>[
        const HomeScreen(),
        const WorldPickerScreen(),
        const LevelPickerScreen(world: 1),
        const LevelPickerScreen(world: 4),
        RewardScreen(result: LevelResult(level: level, notes: const [0, 1, 2])),
        const ParentSettingsScreen(),
        const StickerAlbumScreen(),
        const LevelPickerScreen(world: 8),
      ]) {
        await pumpApp(tester, home: home, size: size);
        await settle(tester);
        await tester.pump(const Duration(seconds: 5));
        expect(tester.takeException(), isNull, reason: '${home.runtimeType} at $size');
      }
      await tester.pumpWidget(const SizedBox());
      await tester.pump(const Duration(seconds: 30));
    });
  }

  testWidgets('home plays the welcome once, then Play → worlds → levels → gameplay', (tester) async {
    final s = await pumpApp(tester);
    await settle(tester);
    final audio = s.audio as ManualClockAudio;
    expect(audio.log.where((e) => e == 'voice:vo_welcome'), hasLength(1));
    expect(tester.takeException(), isNull);

    await tester.tap(find.byKey(const ValueKey('play')));
    await settle(tester);
    expect(find.byType(WorldPickerScreen), findsOneWidget);
    // Nine worlds in a swipeable row: every card can be reached and stays full size.
    final worldRow = find.descendant(of: find.byKey(const ValueKey('world-list')), matching: find.byType(Scrollable));
    for (var w = 1; w <= 9; w++) {
      await tester.scrollUntilVisible(find.byKey(ValueKey('world-$w')), 200, scrollable: worldRow);
      final box = tester.getSize(find.byKey(ValueKey('world-$w')));
      expect(box.height, greaterThanOrEqualTo(160), reason: 'world $w card 160 dp tall');
    }
    await tester.scrollUntilVisible(find.byKey(const ValueKey('world-4')), -200, scrollable: worldRow);
    await tester.pump(const Duration(milliseconds: 300));
    await tester.tap(find.byKey(const ValueKey('world-4')));
    await settle(tester);
    expect(find.byType(LevelPickerScreen), findsOneWidget);
    expect(find.byType(LevelCard), findsNWidgets(6), reason: "world 4 holds the pattern pack");

    await tester.tap(find.byKey(const ValueKey('level-pattern_01')));
    await settle(tester);
    expect(find.byType(GameplayScreen), findsOneWidget);
    expect(audio.log, contains('music:bgm_workshop_02.ogg'));

    // A quick tap on pause does nothing; a 1-second hold opens the menu.
    await tester.tap(find.byKey(const ValueKey('pause')));
    await tester.pump(const Duration(milliseconds: 300));
    expect(find.byKey(const ValueKey('pause-resume')), findsNothing);
    final g = await tester.startGesture(tester.getCenter(find.byKey(const ValueKey('pause'))));
    for (var i = 0; i < 12; i++) {
      await tester.pump(const Duration(milliseconds: 100));
    }
    await g.up();
    await tester.pump();
    expect(find.byKey(const ValueKey('pause-resume')), findsOneWidget);
    expect(audio.paused, isTrue);

    await tester.tap(find.byKey(const ValueKey('pause-resume')));
    await tester.pump();
    expect(audio.paused, isFalse);

    // Android back opens the pause menu instead of leaving mid-level.
    await tester.binding.handlePopRoute();
    await tester.pump();
    expect(find.byKey(const ValueKey('pause-home')), findsOneWidget);
    await tester.tap(find.byKey(const ValueKey('pause-home')));
    await settle(tester);
    expect(find.byType(LevelPickerScreen), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  testWidgets('screen stays on during play, reward and next level; menus let it sleep', (tester) async {
    final calls = <bool>[];
    tester.binding.defaultBinaryMessenger.setMockMethodCallHandler(const MethodChannel('rhythm_workshop/screen'),
        (call) async {
      calls.add(call.arguments as bool);
      return null;
    });
    addTearDown(() => tester.binding.defaultBinaryMessenger
        .setMockMethodCallHandler(const MethodChannel('rhythm_workshop/screen'), null));
    final level = loadLevel('colour_01');
    await pumpApp(tester, home: const LevelPickerScreen(world: 1));
    await settle(tester);
    expect(KeepAwake.holders, 0);
    await tester.tap(find.byKey(const ValueKey('level-colour_01')));
    await settle(tester);
    expect(calls, [true], reason: 'gameplay keeps the screen on');
    // Level done -> reward -> next level: the screen never switches off in between.
    final nav = tester.state<NavigatorState>(find.byType(Navigator));
    nav.pushReplacement(fadeRoute(RewardScreen(result: LevelResult(level: level, notes: const [0, 1]))));
    await settle(tester);
    await tester.pump(const Duration(seconds: 4));
    await settle(tester);
    await tester.tap(find.byKey(const ValueKey('next')));
    await settle(tester);
    expect(find.byType(GameplayScreen), findsOneWidget);
    expect(calls, [true], reason: 'no off/on flicker across screen handovers');
    await tester.binding.handlePopRoute(); // opens the pause menu
    await tester.pump();
    await tester.tap(find.byKey(const ValueKey('pause-home')));
    await settle(tester);
    expect(find.byType(LevelPickerScreen), findsOneWidget);
    expect(calls, [true, false], reason: 'menus let the phone sleep');
    expect(KeepAwake.holders, 0);
  });

  testWidgets('settings: tap on the gear does nothing; long-press + gate opens them', (tester) async {
    final s = await pumpApp(tester);
    await settle(tester);
    await tester.tap(find.byKey(const ValueKey('settings-gear')));
    await tester.pump();
    expect(find.byType(ParentalGate), findsNothing);
    await tester.longPress(find.byKey(const ValueKey('settings-gear')));
    await tester.pumpAndSettle();
    expect(find.byType(ParentalGate), findsOneWidget);
    final text = tester.widget<Text>(find.byKey(const ValueKey('gate-problem'))).data!;
    final m = RegExp(r'(\d) × (\d)').firstMatch(text)!;
    for (final d in '${int.parse(m[1]!) * int.parse(m[2]!)}'.split('')) {
      await tester.tap(find.byKey(ValueKey('gate-key-$d')));
      await tester.pump();
    }
    await settle(tester);
    expect(find.byType(ParentSettingsScreen), findsOneWidget);

    await tester.scrollUntilVisible(find.byKey(const ValueKey('calm-mode')), 150);
    await tester.tap(find.byKey(const ValueKey('calm-mode')));
    await tester.pump();
    expect(s.settings.calmMode, isTrue);
    expect(find.byType(ColorFiltered), findsOneWidget, reason: 'calm mode softens colours app-wide');

    await s.settings.setStars('colour_01', 3);
    await tester.scrollUntilVisible(find.byKey(const ValueKey('reset-progress')), 200);
    await tester.tap(find.byKey(const ValueKey('reset-progress')));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Reset'));
    await tester.pumpAndSettle();
    expect(s.settings.stars('colour_01'), 0);
    expect(s.settings.calmMode, isTrue);
    await tester.scrollUntilVisible(find.textContaining('collects no personal information'), 200);
    expect(find.textContaining('collects no personal information'), findsOneWidget);
  });

  testWidgets('sticker album: finished levels show their sticker, the rest wait; opened from Home', (tester) async {
    SharedPreferences.setMockInitialValues({'stars.colour_01': 3, 'stars.music_03': 3});
    final settings = await GameSettings.load();
    tester.view.physicalSize = const Size(800, 360);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    final services = AppServices(settings: settings, audio: ManualClockAudio());
    await tester.runAsync(services.levels.load);
    await tester.pumpWidget(RhythmWorkshopApp(services: services, home: const HomeScreen()));
    await settle(tester);
    await tester.tap(find.byKey(const ValueKey('album')));
    await settle(tester);
    expect(find.byType(StickerAlbumScreen), findsOneWidget);

    Sticker sticker(String id) => tester.widget<Sticker>(find.byKey(ValueKey('sticker-$id')));
    expect(sticker('colour_01').earned, isTrue);
    expect(sticker('colour_02').earned, isFalse);

    final audio = services.audio as ManualClockAudio;
    final before = audio.log.length;
    await tester.tap(find.byKey(const ValueKey('sticker-colour_02')));
    await tester.pump();
    expect(audio.log.length, before, reason: 'a sticker still to earn does nothing');
    await tester.tap(find.byKey(const ValueKey('sticker-colour_01')));
    await tester.pump(const Duration(milliseconds: 600));
    expect(audio.log.last, startsWith('chime:'), reason: 'an earned sticker wiggles and chimes');

    // The last world's row is reachable by scrolling, and its finished sticker shows.
    final albumList = find.descendant(of: find.byKey(const ValueKey('album-list')), matching: find.byType(Scrollable));
    await tester.scrollUntilVisible(find.byKey(const ValueKey('sticker-music_03')), 200, scrollable: albumList);
    expect(sticker('music_03').earned, isTrue);
    expect(sticker('music_01').earned, isFalse);
    expect(find.byType(Sticker), findsWidgets);
    expect(tester.takeException(), isNull);
  });

  testWidgets('finished levels show stars on the pickers', (tester) async {
    SharedPreferences.setMockInitialValues({'stars.colour_01': 3, 'stars.colour_02': 3});
    final settings = await GameSettings.load();
    tester.view.physicalSize = const Size(800, 360);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    final services = AppServices(settings: settings, audio: ManualClockAudio());
    await tester.runAsync(services.levels.load);
    await tester.pumpWidget(RhythmWorkshopApp(services: services, home: const LevelPickerScreen(world: 1)));
    await settle(tester);
    final done = [for (final c in tester.widgetList<LevelCard>(find.byType(LevelCard))) c.done];
    expect(done, [true, true, false]);
  });

  testWidgets('reward replays the song, then offers again / next and the xylophone', (tester) async {
    final level = loadLevel('colour_01');
    final s = await pumpApp(tester,
        home: RewardScreen(result: LevelResult(level: level, notes: const [0, 1, 2, 3, 4, 5, 0, 1, 2, 3])));
    final audio = s.audio as ManualClockAudio;
    expect(find.byKey(const ValueKey('next')), findsNothing, reason: 'buttons wait for the song');
    await tester.pump(const Duration(seconds: 6));
    await settle(tester);
    expect(audio.log.where((e) => e.startsWith('chime:')), hasLength(10));
    expect(find.byKey(const ValueKey('again')), findsOneWidget);
    expect(find.byKey(const ValueKey('next')), findsOneWidget);
    await tester.tap(find.byKey(const ValueKey('xylo-3')));
    expect(audio.log.last, 'chime:3');
    await tester.pump(const Duration(seconds: 21));
    final before = audio.log.length;
    await tester.tap(find.byKey(const ValueKey('xylo-3')), warnIfMissed: false);
    expect(audio.log.length, before, reason: 'xylophone rests after 20 s');

    await tester.tap(find.byKey(const ValueKey('next')));
    await settle(tester);
    expect(find.byType(GameplayScreen), findsOneWidget);
    expect(audio.log, contains('music:bgm_calm.ogg'));
    await tester.pumpWidget(const SizedBox());
    await tester.pump(const Duration(seconds: 5));
  });

  testWidgets('when the session is over, the reward leads to goodnight, then home', (tester) async {
    final level = loadLevel('colour_01');
    final s = await pumpApp(tester, home: const HomeScreen());
    final nav = tester.state<NavigatorState>(find.byType(Navigator));
    nav.push(MaterialPageRoute<void>(
        builder: (_) => RewardScreen(result: LevelResult(level: level, notes: const [0, 1, 2]), sessionOver: true)));
    await tester.pump();
    await tester.pump(const Duration(seconds: 4));
    await settle(tester);
    expect(find.byType(GoodnightScreen), findsOneWidget);
    expect(find.byKey(const ValueKey('next')), findsNothing);
    final audio = s.audio as ManualClockAudio;
    expect(audio.log, contains('music:bgm_goodnight.ogg'));
    await tester.pump(const Duration(seconds: 2));
    expect(audio.log, contains('voice:vo_goodnight'));
    await tester.pump(GoodnightScreen.length);
    await settle(tester);
    expect(find.byType(HomeScreen), findsOneWidget);
    expect(find.byType(GoodnightScreen), findsNothing);
  });
}
