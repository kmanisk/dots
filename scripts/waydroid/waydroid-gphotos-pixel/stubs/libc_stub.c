#include <stddef.h>
#include <stdint.h>

/* Minimal Android Bionic stub definitions for reproducible cross-linking
 * without needing a full Android NDK sysroot.
 */

int open(const char *pathname, int flags, ...) { return -1; }
long read(int fd, void *buf, size_t count) { return -1; }
long write(int fd, const void *buf, size_t count) { return -1; }
int close(int fd) { return 0; }
int *__errno(void) { static int e = 0; return &e; }
void *malloc(size_t size) { return NULL; }
void free(void *ptr) {}
void *memcpy(void *dst, const void *src, size_t n) { return dst; }
void *memset(void *s, int c, size_t n) { return s; }
size_t strlen(const char *s) { return 0; }
int strcmp(const char *s1, const char *s2) { return 0; }
int strncmp(const char *s1, const char *s2, size_t n) { return 0; }
char *strdup(const char *s) { return NULL; }
int snprintf(char *str, size_t size, const char *format, ...) { return 0; }
int __system_property_get(const char *name, char *value) { return 0; }
void __system_property_read_callback(const void *pi, void (*cb)(void *, const char *, const char *, uint32_t), void *cookie) {}
