def test_checks_each_contact(run):
    run("ex08_check_contacts").should_print(
        "Ada: 01632 960001",
        "Skipping contact 2",
        "Skipping contact 3",
        "Skipping contact 4",
        "Tim: 01632 960003",
        "2 good, 3 skipped",
    )


def test_skips_a_contact_without_a_name(run):
    contacts = '[{"phone": "01632 960004"}, {"name": "Lin", "phone": "01632 960005"}]'
    result = run("ex08_check_contacts", files={"contacts.json": contacts})
    result.should_print("Skipping contact 1", "Lin: 01632 960005", "1 good, 1 skipped")


def test_rejects_a_file_that_is_not_a_list(run):
    result = run("ex08_check_contacts", files={"contacts.json": '{"name": "Ada"}'})
    result.should_print("contacts.json should hold a list")
