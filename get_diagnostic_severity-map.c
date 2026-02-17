#include <macro_map.h>

#define GENERATE_FUNCTIONS(type) /*
*/ void slow_compile_##type##_fn01(void) {} /*
*/ void slow_compile_##type##_fn02(void) {}

MAP(GENERATE_FUNCTIONS, EMPTY,
         char, short
		)
