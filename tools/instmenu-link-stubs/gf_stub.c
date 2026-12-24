typedef void *VP;
int gf_dev_attach(VP *a, const char *b, VP c){return 0;}
int gf_display_attach(VP *a, VP b, unsigned c, VP d){return 0;}
int gf_surface_attach_by_sid(VP *a, VP b, unsigned c){return 0;}
void gf_surface_free(VP a){}
VP gf_surface_get_info(VP a, VP b){return b;}
int gf_context_create(VP *a){return 0;}
int gf_context_set_surface(VP a, VP b){return 0;}
unsigned gf_context_set_fgcolor(VP a, unsigned c){return 0;}
int gf_draw_begin(VP a){return 0;}
void gf_draw_end(VP a){}
int gf_draw_rect(VP a, int b, int c, int d, int e){return 0;}
int gf_draw_flush(VP a){return 0;}
