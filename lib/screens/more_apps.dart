/// "Rate this app" and "More from HomiLabs" in Parent settings (behind the
/// parental gate). Only other free, ad-free HomiLabs apps for children are
/// listed. Names are store titles, so they are not translated.
const moreApps = [
  (name: 'Sensory SafeScape: Autism Calm', package: 'com.homilabs.safescape'),
  (name: 'EchoSteps: Speech Play Lab', package: 'com.homilabs.echosteps'),
  (name: 'Sound Painter: Color My Voice', package: 'com.homilabs.soundpainter'),
  (name: 'Number Rocket: Kids Maths 1-4', package: 'com.homilabs.numberrocket'),
];

const ownPackage = 'com.homilabs.rhythmworkshop';

/// A Play link tagged so Play Console reports installs that came from this app.
String playLink(String package) =>
    'https://play.google.com/store/apps/details?id=$package'
    '&referrer=utm_source%3Drhythmworkshop%26utm_medium%3Dapp%26utm_campaign%3Dcrosspromo';
