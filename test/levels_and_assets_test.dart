import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:rhythm_workshop/art.dart';
import 'package:rhythm_workshop/audio/audio_engine.dart';
import 'package:rhythm_workshop/levels/level.dart';
import 'package:rhythm_workshop/screens/parent_settings_screen.dart';

import 'test_helpers.dart';

/// Checks the content rules from the design against the shipped files.
void main() {
  final levels = loadAllLevels();
  const musicBpm = {
    'bgm_calm.ogg': 70, 'bgm_garden.ogg': 75, 'bgm_workshop_01.ogg': 80, 'bgm_workshop_02.ogg': 90, //
    'bgm_parade.ogg': 100,
  };
  const colourSymbols = {'red': 'circle', 'blue': 'square', 'yellow': 'star', 'green': 'triangle'};

  test('32 levels across 9 worlds (world 4 has the pattern pack, world 5 counts to five), in order', () {
    expect(levels, hasLength(32));
    expect([for (final l in levels) l.index], List.generate(32, (i) => i + 1));
    for (final e in {1: 3, 2: 3, 3: 3, 4: 6, 5: 5, 6: 3, 7: 3, 8: 3, 9: 3}.entries) {
      expect(levels.where((l) => l.world == e.key), hasLength(e.value), reason: 'world ${e.key}');
    }
    expect({for (final l in levels) l.id}, hasLength(32));
    // Worlds appear in order, so "Next" always moves forward through the ladder.
    final worldsInOrder = [for (final l in levels) l.world];
    expect(worldsInOrder, [...worldsInOrder]..sort());
  });

  test('worlds 6-9: every bin has a picture symbol, 2 bins then more, and each bin has its own pictures', () {
    const expected = {
      'animals_01': ['land', 'water'], 'animals_02': ['land', 'sky'], 'animals_03': ['land', 'water', 'sky'],
      'vehicles_01': ['road', 'sea'], 'vehicles_02': ['road', 'air'], 'vehicles_03': ['road', 'sea', 'air'],
      'opposites_01': ['hot', 'cold'], 'opposites_02': ['day', 'night'], 'opposites_03': ['hot', 'cold', 'day', 'night'],
      'music_01': ['hit', 'blow'], 'music_02': ['hit', 'shake'], 'music_03': ['hit', 'blow', 'shake'],
    };
    for (final l in levels.where((l) => l.world >= 6)) {
      expect([for (final b in l.bins) b.id], expected[l.id], reason: l.id);
      for (final b in l.bins) {
        expect(b.symbol, isNotEmpty, reason: '${l.id}/${b.id}');
      }
      final images = [for (final i in l.items) i.image];
      expect(images.toSet(), hasLength(images.length), reason: 'no picture belongs to two bins in ${l.id}');
    }
  });

  test('every level has its own sticker for the album, and the file exists', () {
    final stickers = [for (final l in levels) l.sticker];
    expect(stickers.toSet(), hasLength(levels.length));
    for (final s in stickers) {
      expect(File('assets/images/$s').existsSync(), isTrue, reason: s);
    }
  });

  test('level BPM equals its music BPM (the beat is read from the music)', () {
    for (final l in levels) {
      expect(l.bpm, musicBpm[l.music], reason: l.id);
    }
  });

  test('practice taps only on the first level of worlds 1-3 and 5 (levels 1, 4, 7, 16)', () {
    expect([for (final l in levels) if (l.practiceTaps) l.index], [1, 4, 7, 16]);
  });

  test('pattern levels: every pattern bin exists and longer patterns are A-B-B / A-A-B', () {
    final patterns = {for (final l in levels.where((l) => l.isPattern)) l.id: l.pattern};
    expect(patterns, {
      'pattern_01': ['fruit', 'veg'],
      'pattern_02': ['red', 'blue'],
      'pattern_03': ['fruit', 'veg', 'veg'],
      'pattern_04': ['circle', 'circle', 'square'],
    });
  });

  test('counting levels: bins one to five carry dot symbols; each card shows that many toys', () {
    const words = ['one', 'two', 'three', 'four', 'five'];
    final seen = <String>{};
    for (final l in levels.where((l) => l.sortBy == 'count')) {
      for (final b in l.bins) {
        expect(words, contains(b.id));
        expect(b.symbol, b.id);
        seen.add(b.id);
      }
      for (final i in l.items) {
        final n = int.parse(i.id.split('_').last);
        expect(words[n - 1], i.bin, reason: i.id);
      }
    }
    expect(seen, words.toSet(), reason: 'counting reaches five');
  });

  test('every colour bin carries its shape symbol (never colour alone)', () {
    for (final l in levels.where((l) => l.sortBy == 'colour')) {
      for (final b in l.bins) {
        expect(b.symbol, colourSymbols[b.id], reason: '${l.id}/${b.id}');
      }
    }
  });

  test('every item points at a real bin and every bin has items', () {
    for (final l in levels) {
      final ids = {for (final b in l.bins) b.id};
      for (final i in l.items) {
        expect(ids, contains(i.bin), reason: '${l.id}/${i.id}');
      }
      for (final b in ids) {
        expect(l.items.where((i) => i.bin == b).length, greaterThanOrEqualTo(2), reason: '${l.id}/$b');
      }
      expect(l.itemCount, inInclusiveRange(10, 12), reason: 'design: 10-12 items per level');
      if (l.isPattern) expect(l.pattern.every(ids.contains), isTrue);
    }
  });

  test('size levels use the same picture at two sizes; shapes come in mixed colours', () {
    for (final l in levels.where((l) => l.sortBy == 'size')) {
      final big = {for (final i in l.items.where((i) => i.bin == 'big')) i.image};
      final small = {for (final i in l.items.where((i) => i.bin == 'small')) i.image};
      expect(big, small);
      final smallScale = l.items.firstWhere((i) => i.bin == 'small').scale;
      expect(smallScale, lessThan(0.7));
      expect(smallScale * 86 + 48, greaterThanOrEqualTo(64), reason: 'grab area stays >= 64 dp');
    }
    for (final l in levels.where((l) => l.sortBy == 'shape')) {
      for (final b in l.bins) {
        final colours = {for (final i in l.items.where((i) => i.bin == b.id)) i.id.split('_').last};
        expect(colours.length, greaterThanOrEqualTo(3), reason: 'learn to ignore colour');
      }
    }
  });

  test('all referenced images exist', () {
    for (final l in levels) {
      for (final path in [...l.bins.map((b) => b.image), ...l.items.map((i) => i.image)]) {
        expect(File('assets/images/$path').existsSync(), isTrue, reason: path);
      }
    }
    for (final f in [
      backgroundImage,
      for (var w = 1; w <= 9; w++) worldCardImages[w]!,
      for (final c in ['milo_idle', 'milo_hit_left', 'milo_hit_right', 'milo_celebrate', 'pip_idle', 'pip_clap',
        'pip_point', 'pip_hmm', 'pip_dance', 'pip_wave', 'pip_sleep'])
        'characters/$c.png',
    ]) {
      expect(File('assets/images/$f').existsSync(), isTrue, reason: f);
    }
  });

  test('complete audio manifest, in both languages', () {
    final files = [
      for (final m in ['bgm_calm', 'bgm_garden', 'bgm_workshop_01', 'bgm_workshop_02', 'bgm_parade', 'bgm_goodnight'])
        'bgm/$m.ogg',
      for (final s in ['sfx_pick_up', 'sfx_sparkle', 'sfx_soft_note', 'sfx_whoosh']) 'sfx/$s.wav',
      for (final n in AudioEngine.notes) 'sfx/sfx_note_$n.wav',
      for (final p in ['perc_tap_down', 'perc_tap_up', 'perc_fill']) 'perc/$p.wav',
      for (final lang in ['en', 'ur'])
        for (final v in [
          'vo_welcome', 'vo_prompt_colour', 'vo_prompt_size', 'vo_prompt_shape', 'vo_prompt_food',
          'vo_prompt_pattern', 'vo_prompt_count', 'vo_prompt_count_more', 'vo_prompt_animals', 'vo_prompt_vehicles',
          'vo_prompt_hotcold', 'vo_prompt_daynight', 'vo_prompt_opposites', 'vo_prompt_music', //
          'vo_try_here', 'vo_praise_01', 'vo_praise_02', 'vo_goodnight',
        ])
          'vo/$lang/$v.ogg',
    ];
    for (final f in files) {
      expect(File('assets/audio/$f').existsSync(), isTrue, reason: f);
    }
    for (final l in levels) {
      expect(File('assets/audio/vo/en/${l.voicePrompt}.ogg').existsSync(), isTrue, reason: l.id);
      expect(File('assets/audio/vo/ur/${l.voicePrompt}.ogg').existsSync(), isTrue, reason: l.id);
    }
  });

  test('LevelRepository loads through the asset bundle', () async {
    TestWidgetsFlutterBinding.ensureInitialized();
    final repo = LevelRepository();
    final all = await repo.load();
    expect(all.map((l) => l.id), levels.map((l) => l.id));
    expect(repo.world(4).map((l) => l.index), [10, 11, 12, 13, 14, 15]);
    expect(repo.world(5).map((l) => l.index), [16, 17, 18, 19, 20]);
    expect(repo.world(9).map((l) => l.index), [30, 31, 32]);
    expect(repo.worldCount, 9);
    expect(repo.after(all[3])!.id, all[4].id);
    expect(repo.after(all.last), isNull);
  });

  test('the version shown in Parent settings matches pubspec.yaml', () {
    final m = RegExp(r'^version:\s*(\d+\.\d+\.\d+)\+\d+', multiLine: true).firstMatch(File('pubspec.yaml').readAsStringSync());
    expect(appVersion, m!.group(1));
  });
}
