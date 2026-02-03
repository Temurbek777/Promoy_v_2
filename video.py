import vlc

def play_video_vlc(widget, path, scaling=0):
    """
    Bu funksiya reklama videosini vlc media playerida ishlatib beradi
    Bu funksiya ads.py modulida play_da va play_right_ad funksiyalarida chaqriligan
    """

    instance = vlc.Instance()
    player = instance.media_player_new()

    media = instance.media_new(path)
    media.add_option(":input-repeat=999999")  # 🔁 infinite loo

    player.set_media(media)

    def attach():
        player.set_xwindow(widget.winfo_id())  # Linux
        player.play()
        player.video_set_scale(scaling)  # 0 auto-scale to widget
        player.video_set_aspect_ratio(None)
        player.audio_set_volume(80)

    widget.after(50, attach)

    return player
