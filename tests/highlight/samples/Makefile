# how it is built
CC := clang
OBJECTS = $(SOURCES:.c=.o)

include rules.mk

.PHONY: all
all: shop

shop: $(OBJECTS)
	$(CC) -o $@ $^
	@echo "built $(CC)"

ifeq ($(CC),clang)
CFLAGS += -Wall
endif
