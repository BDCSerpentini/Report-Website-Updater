from matador_reporting.github_publisher import merge_report, PublishError


def test_email_event_is_atomic_and_dealership_scoped():
    initial = {'schema_version': 1, 'months': {'2026-12': {'email': [
        {'location': 'Medina', 'sent': 3}, {'location': 'CDJR', 'sent': 4}]}}}
    result = merge_report(initial, '2026-12', 'email',
                          [{'location': 'CDJR', 'sent': 12}], location='CDJR',
                          published_at='2026-12-01T14:00:00Z')
    assert result['months']['2026-12']['email'] == [
        {'location': 'Medina', 'sent': 3}, {'location': 'CDJR', 'sent': 12}]
    assert len(result['publication_history']) == 1
    event = result['publication_history'][0]
    assert (event['reportMonth'], event['category'], event['location']) == ('2026-12', 'email', 'CDJR')
    assert event['reportLabel'] == 'Email metrics'
    assert 'publication_history' not in initial


def test_no_event_for_unchanged_report():
    prior = {'schema_version': 1, 'months': {'2026-11': {'broadcasts': [
        {'location': 'Medina', 'messaged': 7, 'influenced': 2, 'replyRate': .1}]}}}
    result = merge_report(prior, '2026-11', 'broadcasts',
                          [{'location': 'Medina', 'messaged': 7, 'influenced': 2, 'replyRate': .1}])
    assert result == prior


def test_updates_do_not_replace_existing_history():
    initial = {'schema_version': 1, 'months': {}, 'publication_history': [
        {'id': 'prior', 'category': 'dashboard'}]}
    result = merge_report(initial, '2026-10', 'automations', [
        {'location': 'Medina', 'messaged': 8, 'engaged': 5, 'influenced': 1, 'replyRate': .2}],
        published_at='2026-12-01T14:00:00Z')
    assert result['publication_history'][1]['id'] == 'prior'
    assert result['publication_history'][0]['category'] == 'automations'


def test_invalid_history_prevents_update():
    import pytest
    with pytest.raises(PublishError):
        merge_report({'schema_version': 1, 'months': {}, 'publication_history': 'bad'},
                     '2026-10', 'dashboard', [{'location': 'Medina'}])
