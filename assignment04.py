# -*- coding: utf-8 -*-
# KediXu
# Assignment 4

import string


def freq_count(search_str, word_list):

    for cur_word in word_list:

        count = 0
        start_position = 0

        while True:

            find_position = cur_word.find(search_str, start_position)

            if find_position == -1:
                break

            count += 1
            start_position = find_position + len(search_str)

        print(cur_word, count)


filename = input("Enter filename: ")
search_str = input("Enter substring: ").lower()

script_list = []

with open(filename, "r", encoding="utf-8") as file_handle:

    for line in file_handle:

        clean_line = line.translate(
            str.maketrans("", "", string.punctuation)
        )

        file_word_list = clean_line.split()

        for word in file_word_list:

            word = word.lower()

            if word not in script_list:
                script_list.append(word)

script_list.sort()

freq_count(search_str, script_list)