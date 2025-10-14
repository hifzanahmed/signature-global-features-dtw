from signature_training import SignatureTraining
from signature_verification import SignatureVerificationTraining 

def main():
    #processed_image = ImageProcessor.read_and_preprocess()
    #if processed_image is not None:
    #    print("Image preprocessing completed successfully.")
    #    # Extract features or proceed with training
    #    utils = Utilities()
    #    features = utils.extract_features(processed_image)     
    #    featureList = [features, features]  # Example with two identical features
    #    dtw_distance = SignatureTraining.compute_training_score(featureList)  # Example call with same features
    #    print(" :", dtw_distance)
    #else:
    #    print("Image preprocessing failed.")
    s1 = SignatureTraining.training_genuine('data/saba' , 6)
    s2 = SignatureVerificationTraining.verifiy_test_signature('data/saba/signature10.png')
    print("S1 (Training Score):", s1)
    print("S2 (Verification Score):", s2)   
    score = 0
    if s1 != 0 and s2 != 0:
        score = s1/s2       
    print("Score (S1/S2):", score)
    if score==0 or score > 0.73:
        print("Signature is Genuine") 
    else:
        print("Signature is Forged") 

if __name__ == "__main__":
    main()