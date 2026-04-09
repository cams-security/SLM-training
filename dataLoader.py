import pandas as pd

def getHyphenatedDomains(limit:int, df):
    df = df[df['domain'].str.contains('-', regex=False)]
    benignHyphen = (df.loc[df['label'] == 'benign']).sample(n=int(limit/2))
    malHyphen = (df.loc[df['label'] != 'benign']).sample(n=int(limit/2))

    return benignHyphen, malHyphen


def getNormalDomains(limit:int, df):
    df = df[~df['domain'].str.contains('-', regex=False)]
    benign = (df.loc[df['label'] == 'benign']).sample(n=int(limit/2))
    mal = (df.loc[df['label'] != 'benign']).sample(n=int(limit/2))

    return benign, mal


def main():
    try:
        df = pd.read_csv(r'') #path to file 
    except FileNotFoundError:
        print("File not found")

    benignHyphen, malHyphen = getHyphenatedDomains(limit=1000, df=df)
    benign, mal = getNormalDomains(limit=1000, df=df)
    combined = pd.concat([benignHyphen, malHyphen, benign, mal]).reset_index(drop=True)

    #binarize the labels
    combined.loc[combined['label'] == 'benign', 'label'] = '0'
    combined.loc[combined['label'] == 'dga', 'label'] = '1'

    #remove an indexing column
    combined.drop(combined.columns[0], axis=1, inplace=True)

    combined.to_csv('trainingData.csv', index=False)

    ## next steps for freq counter
    remainingFromCombined = df[~df['domain'].isin(combined['domain'])]
    freqDomains = (remainingFromCombined.loc[remainingFromCombined['label'] == 'benign']).sample(n=50000)
    # to text for freq.py 
    freqDomains['domain'].to_csv('freq_domains.txt', index=False, header=False)

    evaluationDomains = remainingFromCombined[~remainingFromCombined['domain'].isin(freqDomains['domain'])]

    evaluationDomainsBenign = (evaluationDomains[evaluationDomains['label'] == 'benign']).sample(n=50)
    evaluationDomainsMal = (evaluationDomains[evaluationDomains['label'] != 'benign']).sample(n=50)

    evaluationCombined = pd.concat([evaluationDomainsBenign, evaluationDomainsMal]).reset_index(drop=True)

    #binarize the labels again for evaluation data 
    evaluationCombined.loc[evaluationCombined['label'] == 'benign', 'label'] = '0'
    evaluationCombined.loc[evaluationCombined['label'] == 'dga', 'label'] = '1'

    #remove an indexing column
    evaluationCombined.drop(evaluationCombined.columns[0], axis=1, inplace=True)
    evaluationCombined.to_csv("evaluationData.csv", index=False)

    print("Complete")



if __name__ == "__main__":
    main()
