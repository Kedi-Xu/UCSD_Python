# -*- coding: utf-8 -*-


# Name: Kedi Xu

def to_number(num_str):
    return int(num_str)


def add_two(first_number, second_number):
    return first_number + second_number


def cube(number):
    return number ** 3


print(cube(add_two(to_number('2'), to_number('3'))))