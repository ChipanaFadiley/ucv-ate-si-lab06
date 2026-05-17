from lab6_intelligent_search.bayesian.disease_network import inference, model


def test_bayesian_network_is_valid():
    assert model.check_model()


def test_bayesian_inference():
    result = inference.query(
        variables=['Disease'],
        evidence={'Fever': 0, 'Test': 0}
    )

    assert round(float(result.values[0]), 2) == 0.80
    assert round(float(result.values[1]), 2) == 0.20
