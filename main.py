from src.utils.file_loader import FileLoader
from src.extractor.extractor_factory import ExtractorFactory
from src.validation.candidate_validator import CandidateValidator
from src.normalization.candidate_normalizer import CandidateNormalizer
from src.merger.merge_engine import MergeEngine
from src.confidence.candidate_confidence import CandidateConfidence
from src.output.json_generator import JsonGenerator
from src.output.output_writer import OutputWriter

def main():

    files = FileLoader.get_files("data/input")
    validator = CandidateValidator()
    candidates = []

    for file in files:

        print(f"\nProcessing: {file}")

        extractor = ExtractorFactory.get_extractor(file)

        extracted = extractor.extract(file)

        # CSV returns list
        if isinstance(extracted, list):
            extracted_candidates = extracted
        else:
            extracted_candidates = [extracted]
        
        # Validate every candidate
        for candidate in extracted_candidates:
            try:
                validator.validate(candidate)
                candidates.append(candidate)
                print(f"✓ Valid Candidate : {candidate.full_name}")
            except Exception as e:
                print(f"✗ Invalid Candidate : {e}")

    # Normalize every valid candidate
    normalizer = CandidateNormalizer()
    normalized_candidates = []

    for candidate in candidates:
        normalized = normalizer.normalize(candidate)
        normalized_candidates.append(normalized)
        print(f"✓ Normalized : {normalized.full_name}")

    print("\n==========================")

    print("Normalization Completed")

    print("==========================")

    print(f"Normalized Candidates : {len(normalized_candidates)}")

    # Merge normalized candidates
    merge_engine = MergeEngine()
    merged_candidates = merge_engine.merge_candidates(normalized_candidates)

    print("\nMerge Completed")
    print(f"Candidates after merge : {len(merged_candidates)}")

    # Calculate confidence score for every merged candidate
    confidence = CandidateConfidence()

    for candidate in merged_candidates:
        confidence.process(candidate)
        print(f"{candidate.full_name} -> {candidate.overall_confidence}%")

    # Convert merged candidates to JSON
    json_data = JsonGenerator.generate(merged_candidates)
    print(json_data)

    # Save JSON to output file
    OutputWriter.write(json_data, "data/output/canonical_output.json")

    print("\n===================================")
    print("Candidate Data Transformation Completed Successfully")
    print("Output File : data/output/canonical_output.json")
    print("===================================")

    print("\n========================")

    print("Extraction Completed")

    print("========================")

    print(f"Total Candidates : {len(merged_candidates)}")

    print()

    for candidate in merged_candidates:

        print(candidate)

        print("----------------------------")


if __name__ == "__main__":

    main()