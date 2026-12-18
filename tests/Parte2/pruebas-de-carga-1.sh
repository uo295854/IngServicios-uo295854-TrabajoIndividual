#!/bin/bash

date +%T; ab -k -c 1  -t 60 https://156.35.165.6/api/incidents; date +%T;
date +%T; ab -k -c 5  -t 60 https://156.35.165.6/api/incidents; date +%T;
date +%T; ab -k -c 10 -t 60 https://156.35.165.6/api/incidents; date +%T;
date +%T; ab -k -c 25 -t 60 https://156.35.165.6/api/incidents; date +%T;
date +%T; ab -k -c 50 -t 60 https://156.35.165.6/api/incidents; date +%T;