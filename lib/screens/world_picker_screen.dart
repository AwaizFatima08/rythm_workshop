import 'dart:math';

import 'package:flutter/material.dart';

import '../app.dart';
import '../widgets/buttons.dart';
import 'common.dart';
import 'level_picker_screen.dart';

/// One picture card per world (as many worlds as the levels define). Stars show finished levels (no numbers).
class WorldPickerScreen extends StatelessWidget {
  const WorldPickerScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final services = AppScope.of(context);
    final size = MediaQuery.sizeOf(context);
    // About 3.3 cards fit across, so part of the next card always peeks in at the edge
    // (a card is 1.25x as wide as tall, plus 16 dp padding). Never below 160 dp tall.
    final fitH = ((size.width - 112) / 3.3 - 16) / 1.25;
    final cardH = fitH.clamp(160.0, max(160.0, min(320.0, size.height * 0.5))).toDouble();
    final worlds = services.levels.worldCount;
    return Scaffold(
      body: WorkshopBackground(
        child: Stack(
          children: [
            // Full-size cards in a row the child can swipe; the next card peeks in at
            // the edge so it is clear there are more worlds.
            Align(
              alignment: const Alignment(0, 0.15),
              child: SizedBox(
                height: cardH + cardH * 0.16 + 24,
                child: ListView.builder(
                  key: const ValueKey('world-list'),
                  scrollDirection: Axis.horizontal,
                  padding: const EdgeInsets.fromLTRB(88, 0, 24, 0),
                  itemCount: worlds,
                  itemBuilder: (context, i) {
                    final w = i + 1;
                    return Padding(
                      padding: const EdgeInsets.all(8),
                      child: _WorldCard(
                        world: w,
                        height: cardH,
                        stars: services.levels.world(w).where((l) => services.settings.stars(l.id) > 0).length,
                        of: services.levels.world(w).length,
                      ),
                    );
                  },
                ),
              ),
            ),
            const Positioned(top: 8, left: 12, child: BackArrowButton()),
          ],
        ),
      ),
    );
  }
}

class _WorldCard extends StatefulWidget {
  const _WorldCard({required this.world, required this.height, required this.stars, required this.of});

  final int world;
  final double height;
  final int stars;
  final int of;

  @override
  State<_WorldCard> createState() => _WorldCardState();
}

class _WorldCardState extends State<_WorldCard> {
  bool _down = false;

  @override
  Widget build(BuildContext context) {
    return Semantics(
      button: true,
      label: 'World ${widget.world}',
      child: GestureDetector(
        key: ValueKey('world-${widget.world}'),
        onTapDown: (_) => setState(() => _down = true),
        onTapCancel: () => setState(() => _down = false),
        onTapUp: (_) => setState(() => _down = false),
        onTap: () => Navigator.of(context).push(fadeRoute(LevelPickerScreen(world: widget.world))),
        child: AnimatedScale(
          scale: _down ? 0.94 : 1,
          duration: const Duration(milliseconds: 90),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Image.asset('assets/images/worlds/world_${widget.world}.png', height: widget.height),
              const SizedBox(height: 6),
              StarRow(count: widget.stars, of: widget.of, size: widget.height * (widget.of > 3 ? 0.11 : 0.16)),
            ],
          ),
        ),
      ),
    );
  }
}
