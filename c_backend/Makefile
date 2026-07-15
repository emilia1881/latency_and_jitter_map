CC = gcc
CFLAGS = -Wall -pthread

all: pinger

pinger: pinger.c
	$(CC) $(CFLAGS) -o pinger pinger.c

clean:
	rm -f pinger