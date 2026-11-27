import 'package:flutter/widgets.dart';

/// Painted art from homidev (Z-Image), approved by Homi on 2026-11-26.
/// Paths are relative to assets/images/, as Flame's image cache expects.
const backgroundImage = 'zimage/20261126-1443-rhythm-workshop-image-03_raw.png';
const worldCardImages = {
  1: 'zimage/20261126-1447-rhythm-workshop-image-04_raw.png',
  2: 'zimage/20261126-1452-rhythm-workshop-image-02_raw.png',
  3: 'zimage/20261126-1452-rhythm-workshop-image-03_raw.png',
  4: 'zimage/20261126-1452-rhythm-workshop-image-04_raw.png',
  5: 'zimage/20261126-1453-rhythm-workshop-image-01_raw.png',
  6: 'zimage/20261126-1459-rhythm-workshop-image-01_raw.png',
  7: 'zimage/20261126-1507-rhythm-workshop-image-01_raw.png',
  8: 'zimage/20261126-1508-rhythm-workshop-image-01_raw.png',
  9: 'zimage/20261126-1500-rhythm-workshop-image-03_raw.png',
};

/// Frame colour of each world card.
const worldAccents = {
  1: Color(0xFFC62828),
  2: Color(0xFF1E5AA8),
  3: Color(0xFF2E7D32),
  4: Color(0xFFF5A623),
  5: Color(0xFFFFC107),
  6: Color(0xFF7CB342),
  7: Color(0xFF90A4AE),
  8: Color(0xFF5C6BC0),
  9: Color(0xFF8E24AA),
};

/// World card art decoded at 768 px wide (enough for a 10-inch tablet), so cards appear at once and use
/// about half the memory of the full 1024 px painting. The splash screen precaches these.
ImageProvider worldCardProvider(int world) =>
    ResizeImage(AssetImage('assets/images/${worldCardImages[world]}'), width: 768);
