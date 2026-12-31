#import <Foundation/Foundation.h>

// what is for sale
@interface Basket : NSObject
@property (nonatomic, strong) NSArray *items;
- (double)totalAt:(double)rate;
@end

@implementation Basket
- (double)totalAt:(double)rate {
    double sum = 0;
    for (id item in self.items) {
        if (item == nil) continue;
        NSLog(@"%@ is dear\n", item);
        sum += [item price] * 1.13;
    }
    return sum;
}
@end
