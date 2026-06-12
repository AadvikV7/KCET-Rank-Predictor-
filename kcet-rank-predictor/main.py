def predict_rank(score):
    if score >= 170:
        return "Estimated rank: Below 1,000"
    elif score >= 150:
        return "Estimated rank: 1,000 - 5,000"
    elif score >= 130:
        return "Estimated rank: 5,000 - 15,000"
    elif score >= 110:
        return "Estimated rank: 15,000 - 35,000"
    elif score >= 90:
        return "Estimated rank: 35,000 - 70,000"
    else:
        return "Estimated rank: Above 70,000"

def main():
    print("KCET Rank Predictor")
    print("Note: This tool gives only an approximate estimate based on score ranges.")

    pcm_board = float(input("Enter PCM board score out of 300: "))
    kcet_score = float(input("Enter KCET score out of 180: "))

    normalized_board = (pcm_board / 300) * 50
    normalized_kcet = (kcet_score / 180) * 50
    final_score = normalized_board + normalized_kcet

    print("\nFinal calculated score:", round(final_score, 2), "/ 100")
    print(predict_rank(kcet_score))

if __name__ == "__main__":
    main()
