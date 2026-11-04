import 'dart:math';

import 'package:flutter/material.dart';

import '../app.dart';
import '../levels/level.dart';
import '../theme.dart';
import '../widgets/buttons.dart';
import 'common.dart';

/// The sticker album: one row per world, one sticker per level. A finished level's
/// sticker is in full colour; the rest show a faint shadow of what is still to earn.
/// No numbers or text. Stickers come from the stars already saved on the device.
class StickerAlbumScreen extends StatefulWidget {
  const StickerAlbumScreen({super.key});

  @override
  State<StickerAlbumScreen> createState() => _StickerAlbumScreenState();
}

class _StickerAlbumScreenState extends State<StickerAlbumScreen> {
  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    // Decode every sticker up front so the album appears complete, not slot by slot.
    for (final level in AppScope.read(context).levels.all) {
      precacheImage(AssetImage('assets/images/${level.sticker}'), context);
    }
  }

  @override
  Widget build(BuildContext context) {
    final services = AppScope.of(context);
    final h = MediaQuery.sizeOf(context).height;
    final slot = (h * 0.24).clamp(72.0, 140.0);
    return Scaffold(
      body: WorkshopBackground(
        child: Stack(
          children: [
            ListView.builder(
              key: const ValueKey('album-list'),
              padding: const EdgeInsets.fromLTRB(88, 12, 16, 24),
              itemCount: services.levels.worldCount,
              itemBuilder: (context, i) {
                final w = i + 1;
                final levels = services.levels.world(w);
                return Padding(
                  padding: const EdgeInsets.symmetric(vertical: 8),
                  child: Container(
                    padding: const EdgeInsets.all(10),
                    decoration: BoxDecoration(
                      color: const Color(0xEEFFFDF7),
                      borderRadius: BorderRadius.circular(22),
                      border: Border.all(color: Palette.walnut, width: 3),
                    ),
                    child: Row(
                      children: [
                        Image.asset('assets/images/worlds/world_$w.png', height: slot * 0.9),
                        const SizedBox(width: 12),
                        Expanded(
                          child: Wrap(
                            spacing: 10,
                            runSpacing: 10,
                            children: [
                              for (final level in levels)
                                Sticker(
                                  key: ValueKey('sticker-${level.id}'),
                                  level: level,
                                  size: slot,
                                  earned: services.settings.stars(level.id) > 0,
                                  onTap: () => services.audio.playChime(level.index % 6),
                                ),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ),
                );
              },
            ),
            const Positioned(top: 8, left: 12, child: BackArrowButton()),
          ],
        ),
      ),
    );
  }
}

class Sticker extends StatefulWidget {
  const Sticker({super.key, required this.level, required this.size, required this.earned, this.onTap});

  final Level level;
  final double size;
  final bool earned;
  final VoidCallback? onTap;

  @override
  State<Sticker> createState() => _StickerState();
}

class _StickerState extends State<Sticker> with SingleTickerProviderStateMixin {
  late final AnimationController _wiggle =
      AnimationController(vsync: this, duration: const Duration(milliseconds: 500));

  /// A small, stable tilt per sticker so the page looks hand-stuck.
  late final double _tilt = (Random(widget.level.id.hashCode).nextDouble() - 0.5) * 0.16;

  @override
  void dispose() {
    _wiggle.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final picture = Image.asset('assets/images/${widget.level.sticker}', width: widget.size * 0.78);
    return Semantics(
      label: widget.earned ? 'Sticker' : 'Sticker to earn',
      button: widget.earned,
      child: GestureDetector(
        onTap: widget.earned
            ? () {
                _wiggle.forward(from: 0);
                widget.onTap?.call();
              }
            : null,
        child: AnimatedBuilder(
          animation: _wiggle,
          builder: (context, child) => Transform.rotate(
            angle: (widget.earned ? _tilt : 0) + sin(_wiggle.value * pi * 4) * 0.18 * (1 - _wiggle.value),
            child: child,
          ),
          child: Container(
            width: widget.size,
            height: widget.size,
            alignment: Alignment.center,
            decoration: BoxDecoration(
              color: widget.earned ? Colors.white : const Color(0x66FFFFFF),
              borderRadius: BorderRadius.circular(18),
              border: Border.all(
                color: widget.earned ? Palette.walnut : Palette.faded,
                width: widget.earned ? 4 : 3,
              ),
              boxShadow: widget.earned ? const [BoxShadow(color: Color(0x33000000), offset: Offset(0, 4))] : null,
            ),
            child: widget.earned
                ? picture
                : Opacity(
                    opacity: 0.18,
                    child: ColorFiltered(
                      colorFilter: const ColorFilter.mode(Palette.walnut, BlendMode.srcIn),
                      child: picture,
                    ),
                  ),
          ),
        ),
      ),
    );
  }
}
