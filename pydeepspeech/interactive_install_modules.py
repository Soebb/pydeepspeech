import argparse

from pydeepspeech.install_models import URL_PBMM, URL_SCORER, install_deepspeechmodules


def main():
    parser = argparse.ArgumentParser(
        description="Installs pbmm and scorer files for pydeepspeech",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--pbmm", required=True, help="Path or URL to the pbmm file")
    parser.add_argument("--scorer", required=True, help="Path or URL to the scorer file")
    args = parser.parse_args()

    url_pbmm = args.pbmm.strip() or URL_PBMM
    url_scorer = args.scorer.strip() or URL_SCORER
    install_deepspeechmodules(url_pbmm=url_pbmm, url_scorer=url_scorer)


if __name__ == "__main__":
    main()
