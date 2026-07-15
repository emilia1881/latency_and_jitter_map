#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
#include <unistd.h>
#include <string.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>


void* ping_target(void* arg) {
    char* ip_address = (char*)arg;
    char* log_entry = (char*)malloc(256 * sizeof(char)); 
    if (log_entry == NULL) return NULL;

    char command[64];
    snprintf(command, sizeof(command), "ping -c 5 %s", ip_address);

    FILE *fp = popen(command, "r");
    if (fp == NULL) {
        free(log_entry);
        return NULL;
    }

    char path[1035];
    float latencies[5];
    int count = 0;
    while (fgets(path, sizeof(path), fp) != NULL) {
    char *time_str = strstr(path, "time=");
    if (time_str != NULL && count < 5) {
        sscanf(time_str, "time=%f", &latencies[count]);
        count++;

    }

}
    pclose(fp);

//average latency
float sum = 0;
for (int i = 0; i < count; i++) {
    sum += latencies[i];
}
float average = sum / count;
//jitter
float jitter_sum = 0;
for (int i = 1; i < count; i++) {
    float diff = latencies[i] - latencies[i - 1];
    if (diff < 0) {
        diff = -diff;
    }
    jitter_sum += diff;
}
float jitter = jitter_sum / (count - 1);


   if (count > 0) {
    snprintf(log_entry, 256,
        "Target: %s | Status: Success | Avg Latency: %.2f ms | Jitter: %.2f ms\n",
        ip_address, average, jitter);
} else {
    snprintf(log_entry, 256,
        "Target: %s | Status: Failed | Avg Latency: -1 ms | Jitter: -1 ms\n",
        ip_address);
}

    printf("Real ping to %s complete.\n", ip_address);
    
    // return the memory buffer to the main thread
    return (void*)log_entry; 
}

int main() {
    pthread_t thread1, thread2, thread3;
    char* target1 = "8.8.8.8";
    char* target2 = "1.1.1.1";
    char* target3 = "9.9.9.9";

    void *res1, *res2, *res3;

    printf("Spawning processes to test global latency...\n");

    pthread_create(&thread1, NULL, ping_target, target1);
    pthread_create(&thread2, NULL, ping_target, target2);
    pthread_create(&thread3, NULL, ping_target, target3);


    pthread_join(thread1, &res1);
    pthread_join(thread2, &res2);
    pthread_join(thread3, &res3);

    // combining the results into one large string buffer
    char final_output[1024] = "";
    if (res1) { strcat(final_output, (char*)res1); free(res1); }
    if (res2) { strcat(final_output, (char*)res2); free(res2); }
    if (res3) { strcat(final_output, (char*)res3); free(res3); }

    int total_length = strlen(final_output);
    const char *filepath = "ping_results.txt";

    int fd = open(filepath, O_RDWR | O_CREAT | O_TRUNC, 0666);
    if (fd == -1) {
        perror("Error opening file for mmap");
        return 1;
    }

    ftruncate(fd, total_length);

    char *map = mmap(NULL, total_length, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (map == MAP_FAILED) {
        close(fd);%
        perror("Error mapping file");
        return 1;
    }

    memcpy(map, final_output, total_length);

    msync(map, total_length, MS_SYNC);
    munmap(map, total_length);
    close(fd);


    printf("C execution complete. Virtual Memory (mmap) written to %s.\n", filepath);
    return 0;
}