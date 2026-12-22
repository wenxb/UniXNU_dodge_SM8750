/* Weak fallback globals for a baseline macOS kernel before the owner-root
 * storage stack is linked. A selected owner-root implementation provides the
 * strong definitions; the weak ones keep untrusted opens refused (EAUTH).
 */
typedef int dev_t; /* __darwin_dev_t is 32-bit on arm64 */

#define NODEV ((dev_t)-1)

__attribute__((weak, visibility("hidden")))
volatile int native_owner_root_accepted = 0;

__attribute__((weak, visibility("hidden")))
volatile dev_t native_owner_root_mount_device = NODEV;

__attribute__((weak, visibility("hidden")))
void native_exit_trace(int pid, const char *name, int status)
{
    (void)pid;
    (void)name;
    (void)status;
}
