// 独立的应用身份让用户按工具管理「文稿」权限。监听逻辑随包提供。
#include <CoreFoundation/CoreFoundation.h>
#include <errno.h>
#include <limits.h>
#include <spawn.h>
#include <stdio.h>
#include <sys/wait.h>
#include <unistd.h>

extern char **environ;

int main(void) {
    CFBundleRef app = CFBundleGetMainBundle();
    if (!app) {
        return 1;
    }
    CFURLRef entry = CFBundleCopyResourceURL(app, CFSTR("JobsGraphify"), CFSTR("py"), NULL);
    char path[PATH_MAX];
    if (!entry || !CFURLGetFileSystemRepresentation(entry, true, (UInt8 *)path, sizeof(path))) {
        fprintf(stderr, "缺少 JobsGraphify.py\n");
        return 1;
    }
    CFRelease(entry);
    char *argv[] = {"/usr/bin/python3", "-I", "-B", "-S", path, "--jobs-repos", "watch", NULL};
    pid_t child;
    if (posix_spawn(&child, argv[0], NULL, NULL, argv, environ)) {
        return 1;
    }
    int status;
    while (waitpid(child, &status, 0) < 0) {
        if (errno != EINTR) {
            return 1;
        }
    }
    return WIFEXITED(status) ? WEXITSTATUS(status) : 1;
}

