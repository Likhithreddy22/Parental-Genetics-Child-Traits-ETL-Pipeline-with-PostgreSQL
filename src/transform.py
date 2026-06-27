import pandas as pd

def transform(df):

    df['Family_Disease_History'] = df['Family_Disease_History'].fillna('Unknown')

    # df['Father_Blood_Group'] = df['Father_Blood_Group'].astype('category')

    # df['Mother_Blood_Group'] = df['Mother_Blood_Group'].astype('category')

    # df['Father_Eye_Color'] = df['Father_Eye_Color'].astype('category')

    # df['Mother_Eye_Color'] = df['Mother_Eye_Color'].astype('category')

    # df['Father_Hair_Color'] = df['Father_Hair_Color'].astype('category')

    # df['Mother_Hair_Color'] = df['Mother_Hair_Color'].astype('category')

    # df['Predicted_Health_Risk'] = df['Predicted_Health_Risk'].astype('category')

    cat_cols = [
        'Father_Blood_Group',
        'Mother_Blood_Group',
        'Father_Eye_Color',
        'Mother_Eye_Color',
        'Father_Hair_Color',
        'Mother_Hair_Color',
        'Predicted_Health_Risk',
    ]

    df[cat_cols] =df[cat_cols].astype('category')


    return df