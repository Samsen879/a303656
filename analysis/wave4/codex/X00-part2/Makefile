CC ?= cc
CFLAGS ?= -O3 -std=c11 -Wall -Wextra -Wpedantic
BUILD ?= /tmp/x00p2-build
TOOLS := ../../tools
BINS := $(addprefix $(BUILD)/,x00p2_periods x00p2_direct)

all: $(BINS)

$(BUILD)/%: $(TOOLS)/%.c $(TOOLS)/x00p2_arithmetic.h
	mkdir -p $(BUILD)
	$(CC) $(CPPFLAGS) $(CFLAGS) $(LDFLAGS) $< -o $@ $(LDLIBS)

.PHONY: all
