def test_importing_example_upload():
    # raises if pydantic validation on the ExampleUploadEntryPoint fails
    from {{cookiecutter.module_name}}.example_uploads import example_upload_entry_point

    assert example_upload_entry_point.title == 'New Example Upload'
    assert example_upload_entry_point.category == 'Examples'
