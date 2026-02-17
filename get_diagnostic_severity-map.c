#define GENERATE_FUNCTIONS(type) /*
*/ void slow_compile_##type##_fn01(void) {} /*
*/ void slow_compile_##type##_fn02(void) {} /*
*/ void slow_compile_##type##_fn03(void) {} /*
*/ void slow_compile_##type##_fn04(void) {} /*
*/ void slow_compile_##type##_fn05(void) {} /*
*/ void slow_compile_##type##_fn06(void) {} /*
*/ void slow_compile_##type##_fn07(void) {} /*
*/ void slow_compile_##type##_fn08(void) {}

MAP(GENERATE_FUNCTIONS, EMPTY,
         char, short, int, long
		)
