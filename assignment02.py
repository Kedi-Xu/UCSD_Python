# -*- coding: utf-8 -*-
# Name: Kedi Xu

avg_str = 'Average value read: 0.72903'

colon_position = avg_str.find(':')

number_text = avg_str[colon_position + 1:].strip()

average = float(number_text)

print(average)
