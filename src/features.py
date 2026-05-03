import pandas as pd
import numpy as np

def add_features(X):
    X = X.copy()

    X['FamilySize'] = X['SibSp'] + X['Parch'] + 1
    X['IsAlone'] = (X['FamilySize'] == 1).astype(int)
    X['FarePerPerson'] = X['Fare'] / X['FamilySize']
    X['Title'] = X['Name'].str.extract(r' ([A-Za-z]+)\.', expand=False)

    rare_titles = ['Col', 'Rev', 'Major', 'Dr', 'Mlle', 'Lady', 'Sir', 'Jonkheer', 'Don', 'Ms']
    X['Title'] = X['Title'].replace(rare_titles, 'Rare')
    X['Title'] = X['Title'].replace(['Mlle','Ms'], 'Miss')
    X['Title'] = X['Title'].replace(['Mme'], 'Mrs')
    
    X['AgeGroup'] = pd.cut(X['Age'], bins=[0,12,18,35,60,100])

    X = X.drop(['Name'], axis = 1)

    X['FareLog'] = np.log1p(X['Fare'])

    X['IsChild'] = (X['Age'] < 12).astype(int)
    X['Child_3rdClass'] = ((X['IsChild'] == 1) & (X['Pclass'] == 3)).astype(int)

    if 'Cabin' in X.columns:
        X['Deck'] = X['Cabin'].str[0]
        X['Deck'] = X['Deck'].fillna('Unknown')
    else:
        X['Deck'] = 'Unknown'

    # X['TicketGroup'] = X.groupby('Ticket')['Ticket'].transform('count')
    if 'Ticket' in X.columns:
        X['TicketGroup'] = X['Ticket'].astype(str).str[:1]
    else:
        X['TicketGroup'] = 1
    
    return X