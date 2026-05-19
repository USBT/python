# -*- coding: utf-8 -*-
"""
Python Programming for Beginners
Restaurant Calculator for finding tips
Created on Sat May 16 15:20:07 2026

@author: Humayl Fawad
"""

bill=input('what is the total on the bill?: ')
tip_percent=float(input("what % tip would you like to give?: "))
people=input('how many peple are sharing the bill?: ')

print (bill)
print(tip_percent)
print(people) 
tip_amount= float(bill)*tip_percent/100
print("Tip amount = ", str(tip_amount))

tip_per_person = tip_amount/float(people) 
print("Tip amount per person = ", str(tip_per_person))
total_bill=float(bill)+tip_amount
print("Total bill(including tip)=",str(total_bill))
total_per_person = float(total_bill) / float(people)
print("total amount per person=",str(total_per_person))
