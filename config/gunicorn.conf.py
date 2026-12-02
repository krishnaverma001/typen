def post_worker_init(worker):
    from writing.ml.generator import get_generator

    get_generator()