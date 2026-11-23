import 'package:flutter_test/flutter_test.dart';
import 'package:rhythm_workshop/screens/more_apps.dart';

void main() {
  test('Play links are tagged with this app as the source', () {
    expect(
      playLink('com.homilabs.safescape'),
      'https://play.google.com/store/apps/details?id=com.homilabs.safescape'
      '&referrer=utm_source%3Drhythmworkshop%26utm_medium%3Dapp%26utm_campaign%3Dcrosspromo',
    );
  });

  test('More from HomiLabs lists other apps only', () {
    expect(moreApps.map((a) => a.package), isNot(contains(ownPackage)));
    expect(moreApps, hasLength(4));
  });
}
