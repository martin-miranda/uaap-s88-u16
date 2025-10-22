#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Feb  4 09:50:27 2025

@author: martinmiranda
"""

import streamlit as st

with open('title.txt', 'r') as file:
    title = [line.strip() for line in file]

st.set_page_config(
    page_title='{0}'.format(title[0]),
    page_icon=':basketball:',
    layout='wide'
)

st.title(title[0])
#carl = 'https://twitter.com/mc_miranda34'
#pong = 'https://twitter.com/ompongski'
#st.link_button(label='By Carl Miranda (@mc_miranda34)', url=carl, type='primary', icon=':material/person:')
#st.link_button(label='Raw Box Scores from Pong Ducanes (@ompongski)', url=pong, type='primary', icon=':material/insert_chart:')

st.sidebar.success('Select a page above')