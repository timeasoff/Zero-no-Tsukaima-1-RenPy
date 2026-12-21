init python:
    def qa_capture_motion():
        if getattr(store, "qa_motion_name", None):
            store.qa_motion_frame += 1
            qa_art_capture("shake_%s_%02d" % (qa_motion_name, qa_motion_frame))

label qa_stage_shake:
    $ persistent.ps2_art = True
    $ fade_fx("yard_night", duration=0.1)
    window hide
    pause 0.4
    $ qa_art_capture("shake_before")
    $ qa_motion_frame = 0
    $ qa_motion_name = "hit"
    $ hit_fx(duration=1.2, strength=48)
    $ qa_motion_name = "blow"
    $ qa_motion_frame = 0
    $ blow_fx(duration=1.2, strength=48)
    $ qa_motion_name = None
    pause 0.3
    $ qa_art_capture("shake_after")
    "Shake test complete"
    return

testsuite qa_shake:
    testcase native:
        run Language(None)
        skip until screen "main_menu" timeout 30.0
        click "New Game"
        skip until screen "choice" timeout 45.0
        $ store.qa_old_ps2 = persistent.ps2_art
        $ config.periodic_callbacks.append(qa_capture_motion)
        run Jump("qa_stage_shake")
        pause 3.8
        assert "Shake test complete"
        assert eval (qa_motion_frame > 0)
        $ config.periodic_callbacks.remove(qa_capture_motion)
        $ persistent.ps2_art = store.qa_old_ps2
        exit
