testsuite qa_likes:
    testcase overflow:
        skip until screen "main_menu" timeout 30.0
        $ store.qa_saved_likes = {key: get_sympathy(key) for key in sympathy_characters}
        $ store.qa_saved_count = zero_tundele_count
        $ store.qa_saved_known = known_characters.copy()
        $ store.zero_tundele_count = 0
        $ [set_sympathy(key, 0) for key in sympathy_characters]
        assert eval (compute_zero_route() == 6)
        $ set_sympathy("haruna", 100)
        $ set_sympathy("louise", 90)
        $ update_sympathy(30, "louise")
        $ update_sympathy(-10, "louise")
        assert eval (get_sympathy("louise") == 110)
        assert eval (compute_zero_route() == 1)
        $ update_sympathy(10, "haruna")
        assert eval (compute_zero_route() == 6)
        $ set_sympathy("kirche", -100)
        $ update_sympathy(-10, "kirche")
        assert eval (get_sympathy("kirche") == -110)
        $ store.zero_tundele_count = 4
        assert eval (compute_zero_route() == 1)
        $ [set_sympathy(key, score) for key, score in qa_saved_likes.items()]
        $ store.zero_tundele_count = qa_saved_count
        $ store.known_characters = qa_saved_known
        exit
