import pandas as pd
import matplotlib.pyplot as plt

rd_ptrns = pd.read_csv("reading_habits.csv")

print(rd_ptrns['Favorite_Book_Genre'].value_counts())