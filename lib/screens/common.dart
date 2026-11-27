import 'package:flutter/material.dart';

import '../art.dart';
import '../theme.dart';

/// A world's painted card: 5:4, rounded, framed in the world colour with a walnut outline.
class WorldCardArt extends StatelessWidget {
  const WorldCardArt({super.key, required this.world, required this.height});

  final int world;
  final double height;

  @override
  Widget build(BuildContext context) {
    final r = height * 0.12;
    final frame = height * 0.04;
    return Container(
      height: height,
      width: height * 1.25,
      decoration: BoxDecoration(color: Palette.walnut, borderRadius: BorderRadius.circular(r)),
      padding: EdgeInsets.all(height * 0.014),
      child: Container(
        decoration: BoxDecoration(color: worldAccents[world], borderRadius: BorderRadius.circular(r * 0.92)),
        padding: EdgeInsets.all(frame),
        child: ClipRRect(
          borderRadius: BorderRadius.circular(r * 0.7),
          child: Image(image: worldCardProvider(world), fit: BoxFit.cover, gaplessPlayback: true),
        ),
      ),
    );
  }
}

/// The workshop wall and floor behind every child screen.
class WorkshopBackground extends StatelessWidget {
  const WorkshopBackground({super.key, required this.child, this.dim = 0});

  final Widget child;

  /// 0..1 darkening, used by the goodnight scene.
  final double dim;

  @override
  Widget build(BuildContext context) => Stack(
    fit: StackFit.expand,
    children: [
      Image.asset('assets/images/$backgroundImage', fit: BoxFit.cover, alignment: Alignment.bottomCenter),
      if (dim > 0) ColoredBox(color: const Color(0xFF1A2340).withValues(alpha: dim)),
      SafeArea(child: child),
    ],
  );
}

/// Character art from assets/images/characters/.
Widget character(String frame, {double? height, bool flip = false}) {
  final img = Image.asset('assets/images/characters/$frame.png', height: height, gaplessPlayback: true);
  return flip ? Transform.flip(flipX: true, child: img) : img;
}
