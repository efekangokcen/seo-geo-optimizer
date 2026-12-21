"""Draft related buying questions. These are hypotheses, never observed search data."""
import argparse

from reports import host, run


def report(args):
    if args.page:
        host(args.page)
    topic = args.topic.strip()
    if not topic:
        raise ValueError("Supply a product or service")
    questions = [
        ("need", f"{topic} hangi ihtiyacı karşılar?", "Gerçek kullanım örneği"),
        ("price", f"{topic} fiyatını hangi kalemler belirler?", "Güncel teklif ve kapsam"),
        ("scope", f"{topic} teklifine hangi hizmetler dahil?", "Sözleşme ve istisnalar"),
        ("limit", f"{topic} hangi durumlarda uygun olmaz?", "Uygunluk sınırı ve alternatif"),
        ("decision", f"{topic} için karar vermeden önce neyi kontrol etmeliyim?", "Kontrol listesi"),
    ]
    for alt in dict.fromkeys(args.alternative):
        questions.append(("comparison", f"{topic} ile {alt} arasındaki fark nedir?",
                          "Aynı koşullarda doğrulanmış karşılaştırma"))
    for need in dict.fromkeys(args.need):
        questions.append(("constraint", f"{topic}, {need} için uygun mu?", "Koşulu test eden veri"))
    return [dict(intent=i, question=q, evidence=e, candidate_url=args.page, hypothesis=True)
            for i, q, e in questions]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topic")
    parser.add_argument("--alternative", action="append", default=[])
    parser.add_argument("--need", action="append", default=[])
    parser.add_argument("--page")
    run(parser, report)
