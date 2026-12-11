#!/usr/bin/env python3

import sys
import json
import math
from swuapi import request_card_page
import logging, sys

logger = logging.getLogger(__name__)    
logging.basicConfig(stream=sys.stderr, level=logging.INFO)

page_size = 1
cardsets = {}

while (True):
    n = 0
    extras = ""
    for set in cardsets:
        extras += f"&filters[expansion][code][$notIn][{n}]={set}"
        n += 1
    data = request_card_page(0,1,extras)
    if (data["meta"]["pagination"]["pageCount"] <= 0):
        break
    cardsets[data['data'][0]['attributes']['expansion']['data']['attributes']['code']] = data['data'][0]['attributes']['expansion']['data']['attributes']['name']


for expansion in cardsets:
    print(f"{expansion},{cardsets[expansion]}")