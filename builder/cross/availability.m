// iPhone device builds only. Evaluate @available checks through Foundation.
#import <Foundation/Foundation.h>
int __isPlatformVersionAtLeast(unsigned platform, unsigned major, unsigned minor, unsigned patch) {
    if (platform != 2) return 0;
    NSOperatingSystemVersion v = { major, minor, patch };
    return [[NSProcessInfo processInfo] isOperatingSystemAtLeastVersion:v] ? 1 : 0;
}
