import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("covid_vaccine_statewise.csv")

df.columns = df.columns.str.strip().str.replace(" ", "_")

print("\nColumns in dataset:\n", df.columns)

print("\nFirst 5 rows:\n", df.head())

print("\nDataset Info:\n")
print(df.info())

print("\nDataset Description:\n")
print(df.describe())

def get_column(possible_names):
    for name in possible_names:
        if name in df.columns:
            return name
    return None

state_col = get_column(["State"])
first_dose_col = get_column(["First_Dose", "First_Dose_Administered"])
second_dose_col = get_column(["Second_Dose", "Second_Dose_Administered"])
male_col = get_column(["Male_(Doses_Administered)", "Male"])
female_col = get_column(["Female_(Doses_Administered)", "Female"])

if state_col and first_dose_col:
    first_dose = df.groupby(state_col)[first_dose_col].max()
    print("\nFirst Dose State-wise:\n", first_dose)
else:
    print("\nFirst Dose column not found!")

if state_col and second_dose_col:
    second_dose = df.groupby(state_col)[second_dose_col].max()
    print("\nSecond Dose State-wise:\n", second_dose)
else:
    print("\nSecond Dose column not found!")

if male_col:
    male = df[male_col].sum()
    print("\nTotal Males Vaccinated:", male)
else:
    print("\nMale data not found!")

if female_col:
    female = df[female_col].sum()
    print("Total Females Vaccinated:", female)
else:
    print("Female data not found!")


if state_col and first_dose_col:
    first_dose.sort_values(ascending=False).head(10).plot(kind='bar')
    plt.title("Top 10 States - First Dose Vaccination")
    plt.xlabel("State")
    plt.ylabel("First Dose")
    plt.tight_layout()
    plt.show()